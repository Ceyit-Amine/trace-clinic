from time import sleep, perf_counter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import InMemoryMetricReader


def profile():
    sink = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(sink))
    tracer = provider.get_tracer("checkout")
    reader = InMemoryMetricReader()
    meters = MeterProvider(metric_readers=[reader])
    histogram = meters.get_meter("checkout").create_histogram("latency", unit="ms")
    try:
        with tracer.start_as_current_span("checkout") as parent:
            for name, delay in [("lookup", .002), ("shipping", .09), ("tax", .004)]:
                with tracer.start_as_current_span(name):
                    start = perf_counter()
                    sleep(delay)
                    histogram.record((perf_counter()-start)*1000, {"operation": name})
        spans = {s.name: (s.end_time-s.start_time)/1e6 for s in sink.get_finished_spans()
                 if s.parent and s.parent.span_id == parent.get_span_context().span_id}
        metrics = reader.get_metrics_data().resource_metrics[0].scope_metrics[0].metrics
        points = {p.attributes["operation"]: (p.count, p.sum)
                  for m in metrics for p in m.data.data_points}
        return spans, points, max(spans, key=spans.get)
    finally:
        provider.shutdown()
        meters.shutdown()


if __name__ == "__main__":
    print("spans ms, histogram (count, sum), slowest", profile())

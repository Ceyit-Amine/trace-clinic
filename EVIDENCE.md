# Lab 13 execution

UTC 2026-12-30T16:33:55.047740+00:00

## Build

~~~text
$ docker build --progress=plain -t ep25-check-13:local .
Build finished. See image ID below.
Exit 0
~~~

## Image

~~~text
$ docker image inspect ep25-check-13:local --format {{.Id}}
sha256:9bdfc12c9c1b78e49ea2b2f6dbd05a8a91ccc3ba33df25a354b1cd04d1210385
Exit 0
~~~

## Packages

~~~text
$ docker run --rm --network none --memory 1g --cpus 2 ep25-check-13:local python -m pip freeze
opentelemetry-api==1.46.2
opentelemetry-sdk==1.46.2
opentelemetry-semantic-conventions==0.67b2
typing_extensions==4.16.0
Exit 0
~~~

## Demo

~~~text
$ docker run --rm --network none --memory 1g --cpus 2 ep25-check-13:local
spans ms, histogram (count, sum), slowest ({'lookup': 2.4244, 'shipping': 90.281892, 'tax': 4.2244}, {'lookup': (1, 2.1470000000363143), 'shipping': (1, 90.1150920000191), 'tax': (1, 4.109400000004371)}, 'shipping')
Exit 0
~~~

## Acceptance

~~~text
$ docker run --rm --network none --memory 1g --cpus 2 ep25-check-13:local python -m unittest -v
test_diagnosis (test_demo.Acceptance.test_diagnosis) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.107s

OK
Exit 0
~~~

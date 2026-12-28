# Which way did the wavefront tilt?

A pyramid wavefront sensor forms four images of the pupil. A small horizontal tilt redistributes light between the left and right pairs. Can the detector tell two opposite tilts apart?

[This CPU example](pyramid.py) sends a flat wavefront and two opposite tilts through SPECULA’s [ModulatedPyramid](../../specula/processing_objects/modulated_pyramid.py). It compares the total intensity on the right half of the detector with the total on the left.

## Run it

Use Git and [uv](https://docs.astral.sh/uv/) on macOS or Linux. The command loads SPECULA from the checkout and installs dependencies in an isolated Python 3.11 environment.

```sh
git clone --depth 1 --branch noether/example https://github.com/noetherlabs/SPECULA.git
cd SPECULA
PYTHONPATH="$PWD" SPECULA_DISABLE_GPU=1 uv run --no-project --isolated --python 3.11 --with-requirements requirements.txt python examples/noether/pyramid.py
```

## Read the result

```text
Ramp     (right - left) / total
 +0 nm   +0.000000
-75 nm   +0.020891
+75 nm   -0.020891
```

The ramp is the change in optical path from the left edge of the pupil to the right. At 750 nm wavelength, 75 nm across the pupil corresponds to a tilt of 0.1 λ/D. The pyramid uses circular modulation at 3 λ/D with 24 samples per cycle.

With a flat wavefront, both detector halves collect equal light. For the negative ramp, the right half collects more. Reversing the ramp reverses the imbalance. The script checks that the changes from the flat reading have opposite signs and equal magnitudes within numerical tolerance.

The sign depends on how the detector axes are defined. This noiseless simulation checks that convention for one sensor configuration. A real instrument needs its own calibration.

## Credits

Noether Labs added this example to [SPECULA v1.2.0](https://github.com/ArcetriAdaptiveOptics/SPECULA/tree/v1.2.0), developed by the Adaptive Optics group at Arcetri Observatory. The simulator is unchanged. See the [MIT license](../../LICENSE) and cite [Rossi, Puglisi & Agapito (2026)](https://doi.org/10.1117/1.JATIS.12.1.019001) when using SPECULA in research.

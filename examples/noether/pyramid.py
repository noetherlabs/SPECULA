"""Check how opposite wavefront tilts redistribute light on a pyramid sensor."""
import numpy as np
import specula

specula.init(-1)  # Select CPU before importing SPECULA's optical components.

from specula.data_objects.electric_field import ElectricField
from specula.data_objects.simul_params import SimulParams
from specula.lib.make_mask import make_mask
from specula.processing_objects.modulated_pyramid import ModulatedPyramid


def main():
    n = 64
    pitch_m = 0.1
    field = ElectricField(n, n, pitch_m, S0=1)
    field.A = make_mask(n)
    sensor = ModulatedPyramid(
        simul_params=SimulParams(pixel_pupil=n, pixel_pitch=pitch_m),
        wavelengthInNm=750, fov=1.5, pup_diam=24, pup_dist=32,
        output_resolution=64, mod_amp=3.0, mod_step=24, mod_type="circular",
    )
    sensor.inputs["in_ef"].set(field)
    sensor.setup()

    # Pixel-center positions in units of the pupil diameter.
    x = (np.arange(n) + 0.5) / n - 0.5
    signals = []
    print("Ramp     (right - left) / total")
    for step, ramp_nm in enumerate((0, -75, 75), start=1):
        field.phaseInNm[:] = ramp_nm * x
        field.generation_time = step
        sensor.check_ready(step)
        sensor.trigger()
        sensor.post_trigger()

        image = sensor.outputs["out_i"].i
        left, right = np.hsplit(image, 2)
        signals.append((right.sum() - left.sum()) / image.sum())
        print(f"{ramp_nm:+3d} nm   {signals[-1]:+.6f}")

    flat, negative, positive = signals
    np.testing.assert_allclose(negative - flat, flat - positive, atol=1e-6)
    if not (negative - flat) * (positive - flat) < 0:
        raise RuntimeError("Opposite tilts should give opposite changes from flat.")


if __name__ == "__main__":
    main()

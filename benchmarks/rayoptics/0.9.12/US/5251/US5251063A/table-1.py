"""US5251063A/table-1: three-element infrared lens. RayOptics 0.9.12."""

import json

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.analyses import eval_wavefront

WAVELENGTHS = {"43": 4300.0, "34": 3400.0, "52": 5200.0}
WEIGHTS = {"43": 1.0, "34": 0.5, "52": 0.5}
EPD = 2 * 25.576769
FIELDS = {"0": 0.0, "70": 1.980, "100": 2.828}

SILICON = InterpolatedMedium(
    "silicon", pairs=[(3400.0, 3.429186), (4300.0, 3.424332), (5200.0, 3.421818)]
)
GERMANIUM = InterpolatedMedium(
    "germanium", pairs=[(3400.0, 4.034114), (4300.0, 4.0214), (5200.0, 4.014581)]
)

ROWS = [  # radius, thickness, material, CC, AD (r^4), AE (r^6)
    (95.775, 5.7, SILICON, -1.260288, -2.10940e-08, -4.82038e-11),
    (362.56, 9.8, None),
    (-115.48, 4.3, GERMANIUM, -12.095072, 2.05607e-07, -3.62017e-11),
    (-296.4, 40.0, None),
    (39.525, 5.0, SILICON, -0.984138, 8.95639e-07, -2.08363e-11),
    (40.973, 41.47915, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=2.828, flds=list(FIELDS.values()))
osp["wvls"] = WvlSpec([(WAVELENGTHS[k], WEIGHTS[k]) for k in WAVELENGTHS], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, material, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([material] if material else [])])
    if i == 1:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[i].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()
fields = dict(zip(FIELDS, osp["fov"].fields))


def wavefront(field, wavelength, count):
    """Pupil coordinates and path difference in waves on a square grid."""
    grid = eval_wavefront(opm, fields[field], wavelength, 0.0, num_rays=count, check_apertures=False)
    x, y, waves = (np.array(grid[..., k], dtype=float) for k in range(3))
    waves[np.hypot(x, y) > 1 + 1e-9] = np.nan
    return x, y, waves


def strehl(field, wavelength):
    """Peak of the point image: tilt is removed, focus is not."""
    x, y, waves = wavefront(field, wavelength, 41)
    ok = np.isfinite(waves)
    x, y, waves = x[ok], y[ok], waves[ok]
    terms = np.c_[np.ones_like(x), x, y]
    waves = waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]
    return float(abs(np.exp(2j * np.pi * waves).mean()) ** 2)


def mtf(frequencies, count=128):
    """Weighted mean over the wavelengths. On the axis the transfer functions are real."""
    total = np.zeros(len(frequencies))
    ray, _, _ = trace.trace_base(opm, [0.0, 1.0], fields["0"], WAVELENGTHS["43"])
    aperture = abs(float(ray[-2][1][1]))  # sine of the rim ray
    for key, wavelength in WAVELENGTHS.items():
        _, _, waves = wavefront("0", wavelength, count)
        pupil = np.where(np.isfinite(waves), np.exp(2j * np.pi * np.nan_to_num(waves)), 0)
        padded = np.zeros((2 * count, 2 * count), dtype=complex)
        padded[:count, :count] = pupil
        overlap = np.fft.ifft2(abs(np.fft.fft2(padded)) ** 2)[0, :count].real
        # One step of the grid is a shift of 2/(count - 1) pupil radii.
        step = 2 / (count - 1) * aperture / (wavelength * 1e-6)
        total += WEIGHTS[key] * np.interp(frequencies, np.arange(count) * step, overlap / overlap[0])
    return total / sum(WEIGHTS.values())


focal = opm["analysis_results"]["parax_data"].fod.efl
out = {"f": focal, "fno": focal / EPD}
for field in FIELDS:
    for key, wavelength in WAVELENGTHS.items():
        out[f"strehl_{key}_{field}"] = strehl(field, wavelength)
for frequency, result in zip((20, 50, 80, 100), mtf((20, 50, 80, 100))):
    out[f"mtf{frequency}"] = float(result)
print(json.dumps(out))

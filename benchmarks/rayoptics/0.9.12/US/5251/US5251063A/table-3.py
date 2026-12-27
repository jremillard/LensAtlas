"""US5251063A/table-3: fast three-element infrared lens. RayOptics 0.9.12."""

import json

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.analyses import eval_wavefront

WAVELENGTHS = {"9": 9000.0, "8": 8000.0, "12": 12000.0}
EPD = 83.33334
FIELDS = {"0": 0.0, "3p5": 3.5, "5": 5.0}

GERMANIUM = InterpolatedMedium(
    "germanium", pairs=[(8000.0, 4.0056), (9000.0, 4.0042), (12000.0, 4.0019)]
)
ZNSE = InterpolatedMedium("znse", pairs=[(8000.0, 2.41726), (9000.0, 2.4122), (12000.0, 2.39296)])

ROWS = [  # radius (0 is flat), thickness, material, conic
    (70.01694, 7.47307, GERMANIUM, -0.06772),
    (71.50233, 27.0, None, None),
    (-517.42425, 5.63758, ZNSE, -16.82474),
    (-743.63318, 52.44256, None, None),
    (85.02567, 6.55532, GERMANIUM, -0.28703),
    (112.7474, 6.74923, None, None),
    (0.0, 50.38182, None, None),  # stop
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=5.0, flds=list(FIELDS.values()))
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS.values()], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([material] if material else [])])
    if conic is not None:
        sm.ifcs[i].profile = Conic(r=radius, cc=conic)
    if i == 7:
        sm.set_stop()
opm.update_model()
fields = dict(zip(FIELDS, osp["fov"].fields))


def strehl(field, wavelength):
    """Peak of the point image: tilt is removed, focus is not."""
    grid = eval_wavefront(opm, fields[field], wavelength, 0.0, num_rays=41, check_apertures=False)
    x, y, waves = (np.array(grid[..., k], dtype=float) for k in range(3))
    ok = np.isfinite(waves) & (np.hypot(x, y) <= 1 + 1e-9)
    x, y, waves = x[ok], y[ok], waves[ok]
    terms = np.c_[np.ones_like(x), x, y]
    waves = waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]
    return float(abs(np.exp(2j * np.pi * waves).mean()) ** 2)


focal = opm["analysis_results"]["parax_data"].fod.efl
out = {"f": focal, "fno": focal / EPD}
for field in FIELDS:
    for key, wavelength in WAVELENGTHS.items():
        out[f"strehl_{key}_{field}"] = strehl(field, wavelength)
print(json.dumps(out))

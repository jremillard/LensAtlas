"""US5251063A/table-5: fast three-element infrared lens. RayOptics 0.9.12."""

import json

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.analyses import eval_wavefront

WAVELENGTHS = {"9": 9000.0, "8": 8000.0, "12": 12000.0}
EPD = 66.16614
FIELDS = {"0": 0.0, "3p5": 3.5, "5": 5.0}

GERMANIUM = InterpolatedMedium(
    "germanium", pairs=[(8000.0, 4.0056), (9000.0, 4.0042), (12000.0, 4.0019)]
)
ZNS = InterpolatedMedium("zns", pairs=[(8000.0, 2.2228), (9000.0, 2.2123), (12000.0, 2.17)])

ROWS = [  # radius (0 is flat), thickness, material, conic
    (66.70624, 7.47378, GERMANIUM, -0.06888),
    (68.69355, 15.0, None, None),
    (-2421.54311, 5.63812, ZNS, -489.14951),
    (-4863.26768, 52.44758, None, None),
    (101.51108, 6.55595, GERMANIUM, -0.78014),
    (137.03175, 54.38703, None, None),  # stop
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
    if i == 6:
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

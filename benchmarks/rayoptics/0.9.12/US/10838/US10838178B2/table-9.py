"""Miniature camera lens, 6 elements, 1.05 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.003991, 0.00033835, 9.6595e-06),
    4: (-0.27068, -0.020649, 0.0078867, -0.0068378),
    5: (0.0, -0.034699, -0.012735, 0.0055749),
    6: (0.0, 0.010443, 0.0017428, 0.0010943),
    8: (0.0, 0.020555, 0.039139, -0.040377),
    9: (0.0, 0.13558, -0.12554, 0.0021581),
    10: (0.0, -0.046074, -0.10522, -0.032037),
    11: (0.0, -0.1549, 0.021779, -0.024482),
    12: (0.0, -0.030697, -0.016774, 0.0015413),
    13: (0.0, 0.038191, -0.013675, 0.017713),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.476, 1.3, 1.65844),  # 1
    (3.5, 1.902, None),
    (11.914, 0.56, 1.544),
    (1.36, 1.391, None),
    (-3.316, 1.6, 1.64),  # 5
    (-2.052, 0.626, None),
    (0.0, 0.1, None),
    (2.883, 1.235, 1.544),
    (-1.533, 0.088, None),
    (-2.308, 0.48, 1.64),  # 10
    (1.498, 0.04, None),
    (1.98, 1.455, 1.544),
    (-1.859, 0.932, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.3, None),  # 15
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

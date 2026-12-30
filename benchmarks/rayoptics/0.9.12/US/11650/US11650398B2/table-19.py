"""Miniature camera lens, 6 elements, 6.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0077064, -0.020985, 0.041162, -0.050015, 0.039821, -0.02037, 0.0065429, -0.001215, 9.8471e-05),
    2: (0.0, 0.0017609, -0.080174, 0.21402, -0.31601, 0.29518, -0.17604, 0.065258, -0.013738, 0.0012503),
    3: (-0.0238, 0.011884, -0.065454, 0.19409, -0.31801, 0.32631, -0.21431, 0.087128, -0.019839, 0.0019026),
    4: (30.464, -0.036068, 0.045398, -0.0026959, -0.067545, 0.073381, -0.026988, -0.0014338, 0.0030867, -0.00052483),
    5: (26.5021, -0.034603, 0.05017, 0.082024, -0.27003, 0.31763, -0.19078, 0.057824, -0.0069931, 0.0),
    6: (3.5249, -0.018533, 0.090708, -0.29446, 1.0304, -2.2208, 2.8664, -2.1651, 0.88411, -0.15101),
    8: (58.3798, -0.097428, 0.07904, -0.21929, 0.74537, -1.4733, 1.8122, -1.3443, 0.54948, -0.095146),
    9: (99.0, -0.098766, 0.048952, -0.056607, 0.15178, -0.22688, 0.21961, -0.12867, 0.041252, -0.0055901),
    10: (31.8577, -0.017164, -0.066507, 0.061465, -0.051453, 0.031127, -0.014905, 0.0047543, -0.00079624, 5.1325e-05),
    11: (0.0, 0.0077467, -0.064993, 0.054764, -0.035824, 0.016554, -0.0056175, 0.0012506, -0.00015291, 7.6159e-06),
    12: (24.8736, -0.2139, 0.095417, -0.024395, 0.0033849, -0.00067107, 0.00020778, -3.4559e-05, 2.624e-06, -7.4453e-08),
    13: (-13.6528, -0.13788, 0.066863, -0.020785, 0.0040377, -0.00050761, 3.9282e-05, -1.732e-06, 3.7892e-08, -2.8392e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8867, 0.3428, 1.55),  # 1
    (4.0056, 0.12, None),
    (2.3492, 0.8019, 1.55),
    (29.0, 0.0794, None),
    (10.1688, 0.342, 1.67),  # 5
    (3.0973, 0.3063, None),
    (0.0, 0.449, None),
    (13.5935, 0.2375, 1.55),
    (13.5306, 0.9583, None),
    (-9.2421, 0.5031, 1.67),  # 10
    (-4.3464, 0.6382, None),
    (11.7275, 0.2382, 1.55),
    (2.3361, 0.9697, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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

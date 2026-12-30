"""Miniature camera lens, 7 elements, 4.8309 mm, f/1.6624. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9977, -0.0046, -0.0139, -0.024, 0.0712, -0.0925, 0.0658, -0.0257, 0.0051, -0.0004),
    2: (-10.008, 0.0879, -0.2624, 0.4378, -0.5581, 0.4751, -0.2476, 0.0753, -0.0122, 0.0008),
    3: (-0.5121, -0.0082, 0.0297, -0.2049, 0.402, -0.4509, 0.3219, -0.1392, 0.0325, -0.0031),
    4: (42.587, -0.0077, -0.0816, 0.5107, -1.169, 1.3206, -0.8193, 0.2839, -0.0514, 0.0038),
    5: (14.891, -0.0724, 0.0409, 0.4245, -1.2505, 1.5731, -1.0799, 0.4229, -0.0892, 0.0079),
    6: (1.8054, -0.0886, 0.1906, -0.2777, 0.2837, -0.2167, 0.1131, -0.0327, 0.0033, 0.0002),
    7: (-10.152, 0.028, -0.4038, 1.2639, -2.2626, 2.4845, -1.6998, 0.7029, -0.16, 0.0153),
    8: (1.7534, -0.0643, 0.1117, -0.3935, 0.7438, -0.8306, 0.565, -0.2306, 0.0519, -0.005),
    9: (-44.62, 0.0891, -0.1333, 0.115, -0.0807, 0.043, -0.017, 0.0044, -0.0006, 4e-05),
    10: (-4.9001, 0.0976, -0.137, 0.0999, -0.0465, 0.0132, -0.0022, 0.0002, -1e-05, 2e-07),
    11: (-13.159, 0.0954, -0.1535, 0.1202, -0.0703, 0.0264, -0.006, 0.0008, -6e-05, 2e-06),
    12: (0.7792, -0.0211, -0.0288, 0.0188, -0.0093, 0.003, -0.0006, 6e-05, -4e-06, 9e-08),
    13: (-0.8786, -0.3003, 0.0918, -0.0015, -0.0073, 0.0023, -0.0004, 3e-05, -1e-06, 3e-08),
    14: (-1.3086, -0.2504, 0.1203, -0.0427, 0.0114, -0.0021, 0.0003, -2e-05, 9e-07, -2e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3878602, 0.35, 1.546),  # 1
    (2.621324, 0.10425, None),
    (2.5382264, 0.7, 1.546),
    (36.207255, 0.025, None),
    (7.7960711, 0.23, 1.679),  # 5
    (3.4912075, 0.396134, None),
    (5.4331241, 0.505386, 1.546),
    (9.3905062, 0.443673, None),
    (4.6788866, 0.484222, 1.546),
    (9.5732832, 0.475792, None),  # 10
    (7.1894204, 0.475353, 1.679),
    (3.8397107, 0.215445, None),
    (1.8137383, 0.559854, 1.546),
    (1.3872365, 0.230078, None),
    (0.0, 0.11, 1.518),  # 15
    (0.0, 0.635, None),  # 16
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

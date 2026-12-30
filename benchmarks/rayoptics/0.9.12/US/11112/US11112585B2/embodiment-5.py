"""Miniature camera lens, 6 elements, 3.99 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0033, -0.0068592, 0.039455, -0.12493, 0.25518, -0.34688, 0.30746, -0.1707, 0.053604, -0.0072944),
    2: (-99.0, -0.097394, 0.506, -1.4157, 2.6897, -3.5407, 3.1505, -1.8, 0.5938, -0.085838),
    3: (-0.8984, -0.19426, 0.71008, -1.8279, 3.4927, -4.7357, 4.415, -2.6731, 0.94467, -0.1478),
    4: (-0.242, -0.11079, 0.19965, 0.22466, -2.4925, 7.6641, -12.811, 12.454, -6.6082, 1.487),
    5: (-99.0, -0.068889, 0.010668, -0.020201, -0.39764, 1.7836, -3.8487, 4.5276, -2.7934, 0.70906),
    6: (-99.0, -0.14088, -0.020997, 0.31098, -0.92031, 1.4043, -1.4238, 0.95946, -0.37343, 0.061222),
    7: (99.0, -0.2306, 0.098543, -0.071579, 0.33327, -0.82682, 0.84259, -0.37416, 0.056234, 0.0020729),
    8: (99.0, -0.17305, 0.048929, -0.014729, 0.14514, -0.32423, 0.31426, -0.1586, 0.041767, -0.0045935),
    9: (-99.0, -0.019063, -0.069338, 0.049969, -0.0068252, -0.01011, 0.003017, 0.001311, -0.00065156, 7.0989e-05),
    10: (-7.6092, -0.093099, 0.11356, -0.15358, 0.12798, -0.058007, 0.015042, -0.0022508, 0.00018149, -6.137e-06),
    11: (-2.3565, -0.12528, 0.036091, -0.010099, 0.016027, -0.009305, 0.0025756, -0.0003856, 3.0398e-05, -9.9627e-07),
    12: (-11.1808, -0.099583, 0.056747, -0.027487, 0.010241, -0.0028039, 0.00052968, -6.4879e-05, 4.6187e-06, -1.438e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7083, 0.8485, 1.55),  # 1
    (33.1558, 0.0394, None),
    (4.245, 0.2, 1.67),
    (2.1379, 0.3611, None),
    (40.3454, 0.5025, 1.55),  # 5
    (-40.3289, 0.1281, None),
    (-200.0, 0.3017, 1.67),
    (57.725, 0.2756, None),
    (40.2117, 0.6549, 1.55),
    (-1.4642, 0.3351, None),  # 10
    (-3.1157, 0.3716, 1.54),
    (1.7307, 0.2076, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5141, None),  # 14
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

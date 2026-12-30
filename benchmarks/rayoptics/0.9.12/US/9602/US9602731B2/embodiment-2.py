"""Wide-angle lens, 6 elements, 2 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.77577, -0.013883, 0.0020332, -0.0001348, 4.1148e-06, 0.0, 0.0),
    2: (-0.86801, -0.0016178, 0.0025925, -0.0016205, 0.00090545, 0.0, 0.0),
    3: (16.471, -0.024691, 0.00072677, 0.0046834, -0.0021671, 0.00065808, 0.0),
    4: (-19.829, 0.040184, 0.020455, -0.069494, 0.043068, -0.010367, 0.0),
    5: (9.7295, 0.16805, -0.13407, 0.00037576, -0.010017, 0.0, 0.0),
    6: (31.884, -0.20056, 0.18606, -0.20516, 0.09987, 0.0, 0.0),
    8: (-6.2878, -0.0095333, -0.00507, -0.016515, 0.0042845, 0.0, 0.0),
    9: (-0.41998, 0.088047, -0.12879, 0.13813, -0.071978, 0.01456, 0.0),
    10: (-3.1155, 0.060043, -0.13176, 0.13817, -0.07168, 0.014989, 0.0),
    11: (-87.056, 0.11899, -0.015316, -0.0078675, 0.0020965, 0.00013767, -5.0075e-05),
    12: (-6.654, -0.028162, 0.010667, -0.002463, 0.00033846, -1.938e-05, -4.4909e-07),
    13: (-0.6724, -0.071865, 0.015406, -0.0027094, 0.0002728, -8.1268e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.555, 0.531, 1.544),  # 1
    (1.389, 1.442, None),
    (-6.708, 1.465, 1.583),
    (-2.86, 0.119, None),
    (-3.594, 0.5, 1.514),  # 5
    (-5.885, -0.016, None),
    (0.0, 0.311, None),
    (1.617, 1.448, 1.544),
    (-1.344, 0.117, None),
    (-1.013, 0.5, 1.633),  # 10
    (-8.071, 0.388, None),
    (1.863, 0.742, 1.53),
    (2.37, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.644, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))

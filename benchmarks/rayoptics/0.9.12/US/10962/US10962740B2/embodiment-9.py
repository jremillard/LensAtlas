"""Miniature camera lens, 7 elements, 3.98 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.7927, -0.015025, 0.028315, -0.097482, 0.15063, -0.13397, 0.062078, -0.012237, 0.0),
    2: (-3.0059, -0.082352, -0.033533, 0.22928, -0.33732, 0.2577, -0.10499, 0.017721, 0.0),
    3: (-45.5264, 0.03851, -0.3274, 0.71402, -0.85837, 0.62393, -0.25461, 0.044861, 0.0),
    4: (2.4488, -0.065506, -0.071648, 0.22714, -0.3001, 0.23908, -0.10479, 0.019774, 0.0),
    5: (71.7192, -0.02932, 0.047383, -0.32735, 0.74385, -0.94121, 0.6214, -0.17081, 0.0),
    6: (-67.8548, -0.065453, -0.057569, 0.044032, -0.14677, 0.1936, -0.10214, 0.017862, 0.0),
    7: (1.0357, 0.12357, -0.32777, 0.60275, -0.86993, 0.84053, -0.43553, 0.094546, 0.0),
    8: (1.9668, 0.021733, -0.016776, 0.038114, -0.049308, 0.036876, -0.014978, 0.0028399, 0.0),
    9: (2.1669, -0.1752, 0.19799, -0.19505, 0.13399, -0.063933, 0.01745, -0.0019531, 0.0),
    10: (2.8294, -0.12295, 0.050415, -0.037178, 0.031372, -0.018655, 0.0055553, -0.00061295, 0.0),
    11: (-54.3027, 0.058603, -0.016145, -0.032633, 0.033241, -0.0179, 0.0045432, -0.00041641, 0.0),
    12: (-13.3253, 0.041746, 0.038582, -0.035549, 0.0070528, 0.0003002, -0.0002193, 1.689e-05, 0.0),
    13: (6.4903, -0.18793, 0.099813, -0.048346, 0.020399, -0.0052398, 0.00073391, -5.0346e-05, 1.2132e-06),
    14: (-6.7932, -0.092473, 0.042748, -0.014479, 0.0031889, -0.00043293, 3.55e-05, -1.626e-06, 3.1866e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.903, 0.7021, 1.55),  # 1
    (4.8204, 0.0615, None),
    (3.2546, 0.25, 1.76),
    (2.5272, 0.2912, None),
    (10.1415, 0.5496, 1.55),  # 5
    (-9.5543, 0.2149, None),
    (-1.821, 0.25, 1.76),
    (-2.8309, 0.0368, None),
    (3.3635, 0.4725, 1.74),
    (4.6248, 0.2984, None),  # 10
    (6.2999, 0.5712, 1.59),
    (-2.417, 0.4392, None),
    (-16.3701, 0.36, 1.54),
    (1.4383, 0.6232, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.0753, None),
    (0.0, -0.041319, None),  # 17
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))

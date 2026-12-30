"""Miniature camera lens, 5 elements, 6.01 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.34441, 0.0089764, 0.012167, -0.022948, 0.024697, -0.010205, 0.0),
    3: (11.931, 0.08364, -0.16051, 0.22945, -0.16276, 0.041145, 0.0),
    4: (-53.276, 0.037982, -0.15776, 0.31342, -0.23472, 0.052096, 0.0),
    5: (-2.5729, 0.0085777, 0.090547, -0.15703, 0.50203, -0.35029, 0.0),
    6: (6.2484e-07, 0.11085, 0.014175, 0.021246, 0.21352, -0.18757, 0.0),
    7: (7.4773, 0.12268, 0.0308, 0.00057032, 0.12387, -0.095695, 0.0),
    8: (30.296, -0.024624, -0.042625, 0.010511, 0.0021431, 0.0002541, 0.0),
    9: (-13.446, -0.036196, -0.050774, 0.030767, -0.0098513, 0.0016311, 0.0),
    10: (-16.711, -0.1382, 0.027731, 0.014272, -0.0084474, 0.0011797, 0.0),
    11: (0.063209, -0.19117, 0.07815, -0.0249, 0.005264, -0.00081005, 6.3812e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.39, None),  # 1
    (1.576, 0.755, 1.544),
    (-7.189, 0.047, None),
    (6.145, 0.25, 1.639),
    (1.748, 0.487, None),  # 5
    (-2.628, 0.25, 1.544),
    (-4.606, 1.334, None),
    (-8.46, 0.415, 1.639),
    (-3.842, 0.457, None),
    (7.092, 0.3, 1.544),  # 10
    (2.478, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.607, None),  # 13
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

"""Miniature camera lens, 5 elements, 7 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0027367, 0.00028779, -0.0043661, 0.0030069, -0.0012282),
    3: (-10.0119, 0.04079, -0.018379, 0.022562, -0.017706, 0.004964),
    4: (10.022, 0.046151, 0.05832, -0.020919, -0.012846, 0.0088283),
    5: (7.2902, 0.036028, 0.11436, -0.019022, 0.0047992, -0.0034079),
    6: (0.0, 0.16639, 0.056754, -0.012238, -0.018648, 0.019292),
    7: (8.1261, 0.15353, 0.081427, -0.15773, 0.15303, -0.046064),
    8: (0.0, -0.032628, 0.019535, -0.016716, -0.0020132, 0.0020112),
    9: (0.0, 0.015173, -0.012252, 0.0033611, -0.0025303, 0.00084038),
    10: (-4.7688, -0.14736, 0.076335, -0.025539, 0.0055897, -0.0005029),
    11: (0.0, -0.083741, 0.04266, -0.0084866, 0.00012183, 7.2785e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.592, None),  # 1
    (1.5457, 0.898, 1.53463),
    (-127.7249, 0.129, None),
    (6.6065, 0.251, 1.91266),
    (2.809, 0.443, None),  # 5
    (9.6183, 0.293, 1.53463),
    (3.4694, 1.766, None),
    (-2.6432, 0.696, 1.632445),
    (-1.8663, 0.106, None),
    (-1.4933, 0.33, 1.53463),  # 10
    (-4.1588, 0.649, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.13, None),  # 13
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

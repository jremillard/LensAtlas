"""Miniature camera lens, 4 elements, 2.84 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.9792, 0.057656, 0.15492, -0.40843, 0.66156, -0.65882, 0.35846, -0.082564),
    2: (-10.3637, -0.21118, 0.46538, -0.70407, 0.62204, -0.29083, 0.054097, -0.0010185),
    3: (-3.0094, -0.25016, 1.0871, -2.5703, 2.942, -1.8363, 0.60013, -0.075577),
    4: (-3.3591, 0.33201, -0.50064, 0.45997, -0.75772, 1.0476, -0.70874, 0.18106),
    5: (-99.0, -0.41099, 1.5485, -3.8067, 5.2501, -4.1148, 1.8013, -0.36118),
    6: (-50.1724, -1.0543, 2.4389, -4.3901, 5.0355, -3.4278, 1.3028, -0.213),
    7: (-7.8387, -0.048643, -0.1964, 0.24119, -0.12941, 0.038928, -0.0065604, 0.0004751),
    8: (-14.2896, 0.11913, -0.23973, 0.14747, -0.046378, 0.0063258, 7.1637e-05, -7.6071e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6084, 0.3224, 1.62),  # 1
    (1.065, 0.0807, None),
    (0.7291, 0.4325, 1.53),
    (1.3465, 0.634, None),
    (-15.1732, 0.3427, 1.53),  # 5
    (1.3865, 0.1296, None),
    (0.7259, 1.1003, 1.53),
    (3.0589, 0.1951, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5526, None),  # 10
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
print(json.dumps(out))

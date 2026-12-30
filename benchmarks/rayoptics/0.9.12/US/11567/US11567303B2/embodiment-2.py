"""Miniature camera lens, 5 elements, 6.735 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.045974, -0.0044437, 0.0018917, -0.0054304, 0.0033763, -0.00081498, -0.00035208, 0.00014638),
    2: (33.914, 0.027011, -0.0049805, 0.0055952, -0.0013759, 0.00057683, -0.00078531, 0.00035484),
    3: (102.45, 0.01775, 0.0074476, 0.0032493, -0.0017108, -0.00024098, -8.6933e-05, 0.00019623),
    4: (1.5338, -0.027789, 0.0065066, 0.0094963, -0.0085623, 0.0013439, 0.0036233, -0.0038395),
    5: (-3.2525, -0.0016413, 0.0082229, -0.0076721, 0.016773, -0.0003177, -0.0079134, 0.0036238),
    6: (-1.6199, -0.049217, 0.00091553, -0.030511, 0.0093117, 0.0069123, -0.019242, 0.004668),
    7: (-0.095934, -0.016489, -0.033336, -0.007917, -0.001151, -0.0068932, -0.010364, 0.0),
    8: (-60.485, -0.041095, 0.020555, 0.00082542, -0.00059976, -0.00028105, 0.00025816, -8.2057e-05),
    9: (412.34, -0.094366, 0.02599, 0.0072635, -0.00087413, -0.00041134, 2.5568e-05, -5.5175e-06),
    10: (8.7968, -0.070158, 0.010701, -0.00064388, -7.5566e-05, -3.7317e-05, 2.1424e-05, -2.8863e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.854, 0.872, 1.6461),  # 1
    (-8.521, 0.078, None),
    (-14.001, 0.24, 1.661),
    (1.989, 0.201, None),
    (2.937, 1.183, 1.5806),  # 5
    (3.593, 0.367, None),
    (-19.724, 1.05, 1.661),
    (6.72, 0.285, None),
    (-32.271, 1.0, 1.661),
    (-11.494, 0.167, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.823, None),  # 12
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

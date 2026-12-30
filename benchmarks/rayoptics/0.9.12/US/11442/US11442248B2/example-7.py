"""Wide-angle lens, 6 elements, 2.36 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.1308, -0.04626, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.1268, 0.04746, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.008456, 0.1187, -0.3366, 0.3879, 0.0, 0.0, 0.0),
    5: (0.0, -0.02579, 0.006158, -0.3372, 0.295, 0.0, 0.0, 0.0),
    6: (0.0, 0.03409, 0.005121, 0.01884, -0.05584, 0.0, 0.0, 0.0),
    7: (0.0, -0.0342, 0.494, -0.4674, 0.1493, 0.0, 0.0, 0.0),
    8: (0.0, 0.6914, -0.8402, 0.6402, -0.1493, 0.0, 0.0, 0.0),
    9: (0.0, 0.7434, -0.9196, 0.5477, 0.04575, -0.2037, 0.07586, -0.007733),
    10: (0.0, -0.4619, 0.3243, -0.07935, 0.01707, -0.0858, 0.06566, -0.01514),
    11: (0.0, -0.3811, 0.2528, -0.1274, 0.04498, -0.01447, 0.00194, 4.905e-05),
    12: (0.0, 0.3455, -0.3654, 0.1768, -0.02492, -0.01415, 0.006081, -0.0006664),
    13: (0.0, 0.1459, -0.1224, 0.03579, -0.002005, -0.001361, 0.0002959, -1.786e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.408, 0.299, 1.5371),  # 1
    (0.725, 0.654, None),
    (0.0, 0.0, None),
    (9.059, 0.61, 1.5371),
    (-1.335, 0.028, None),  # 5
    (2.04, 0.663, 1.5371),
    (-1.931, 0.038, None),
    (-1.282, 0.249, 1.6689),
    (-4.101, 0.744, None),
    (2.682, 0.25, 1.5371),  # 10
    (1.668, 0.116, None),
    (-5.355, 0.345, 1.6689),
    (-100.249, 0.1, None),
    (0.0, 0.21, 1.5187),
    (0.0, 0.414, None),  # 15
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

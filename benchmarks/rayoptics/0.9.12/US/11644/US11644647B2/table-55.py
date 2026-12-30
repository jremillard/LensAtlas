"""Miniature camera lens, 7 elements, 4.966 mm, f/2.365. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1525, 0.0035, 0.0054, -0.0238, 0.0587, -0.0925, 0.0808, -0.0376, 0.0069, 0.0),
    2: (-36.188, -0.0554, 0.191, -0.4954, 0.9092, -1.1194, 0.849, -0.3546, 0.0617, 0.0),
    3: (-0.1164, -0.0883, 0.2264, -0.5273, 0.9947, -1.274, 1.0104, -0.4343, 0.076, 0.0),
    4: (0.3326, -0.0462, 0.097, -0.2316, 0.5455, -0.848, 0.7854, -0.3759, 0.0708, 0.0),
    5: (51.758, -0.0119, -0.0911, 0.3617, -0.9067, 1.3845, -1.3014, 0.6835, -0.1493, 0.0),
    6: (42.164, 0.0924, -0.5269, 1.3558, -2.2584, 2.5093, -1.8107, 0.7611, -0.139, 0.0),
    7: (-4.7579, 0.1336, -0.5938, 1.261, -1.8115, 1.7924, -1.1666, 0.4427, -0.0728, 0.0),
    8: (-3.4393, 0.0471, -0.1842, 0.2886, -0.3575, 0.3273, -0.1971, 0.067, -0.0093, 0.0),
    9: (-8.5449, -0.0502, -0.0588, 0.1599, -0.2027, 0.1398, -0.0542, 0.0105, -0.0007, 0.0),
    10: (-18.064, -0.044, -0.0734, 0.1425, -0.1303, 0.0691, -0.0217, 0.0038, -0.0003, 0.0),
    11: (-4.6497, 0.0633, -0.1193, 0.0882, -0.0426, 0.0135, -0.0028, 0.0004, -2e-05, 0.0),
    12: (-50.0, 0.034, -0.0497, 0.0246, -0.0072, 0.0013, -0.0001, 7e-06, -2e-07, 0.0),
    13: (-2.4291, -0.1201, 0.0167, 0.0022, -0.0009, 0.0001, -6e-06, 1e-07, 9e-10, 0.0),
    14: (-1.0032, -0.1111, 0.0248, -0.0032, -0.0001, 0.0001, -2e-05, 2e-06, -8e-08, 1e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.883, 0.5872, 1.546),  # 1
    (18.0733, 0.0492, None),
    (4.5995, 0.23, 1.667),
    (2.5464, 0.3929, None),
    (-21.7546, 0.2745, 1.546),  # 5
    (-13.5144, 0.0611, None),
    (25.3349, 0.2655, 1.546),
    (25.336, 0.371, None),
    (9.4682, 0.393, 1.656),
    (5.1029, 0.379, None),  # 10
    (6.4162, 0.8885, 1.546),
    (6.3521, 0.046, None),
    (1.9665, 0.8854, 1.536),
    (1.7699, 0.3098, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.6537, None),  # 16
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

"""Miniature camera lens, 7 elements, 4.2 mm, f/1.590. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6693, 0.019, 0.0045, 0.0138, -0.041, 0.0654, -0.0558, 0.0249, -0.0047, 0.0),
    2: (51.354, -0.0646, 0.1594, -0.2048, 0.0809, 0.1061, -0.1535, 0.0751, -0.0134, 0.0),
    3: (-6.8814, -0.1184, 0.2116, -0.2405, 0.0747, 0.1828, -0.2452, 0.1235, -0.0229, 0.0),
    4: (-1.4466, -0.0499, -0.0095, 0.3771, -1.1385, 1.8052, -1.5802, 0.7251, -0.1318, 0.0),
    5: (0.0, -0.0499, -0.0342, 0.0831, -0.3182, 0.5579, -0.5566, 0.305, -0.0691, 0.0),
    6: (0.0, -0.0934, -0.0586, 0.1916, -0.4553, 0.5166, -0.3324, 0.1317, -0.0262, 0.0),
    7: (18.234, -0.1289, -0.0804, 0.1149, 0.0235, -0.43, 0.5839, -0.3172, 0.0637, 0.0),
    8: (-99.0, 0.0227, -0.4036, 0.4973, -0.4749, 0.3803, -0.201, 0.055, -0.0054, 0.0),
    9: (-36.527, 0.0274, -0.2464, 0.1066, 0.0955, -0.0649, -0.0225, 0.0256, -0.0053, 0.0),
    10: (-0.0175, 0.1824, -0.4161, 0.4182, -0.2413, 0.0789, -0.0128, 0.0006, 3e-05, 0.0),
    11: (-99.0, 0.0729, -0.1636, 0.155, -0.0934, 0.0312, -0.0057, 0.0005, -2e-05, 0.0),
    12: (-2.7695, 0.107, -0.0898, 0.0394, -0.0119, 0.0025, -0.0003, 2e-05, -7e-07, 0.0),
    13: (-9.7133, 0.0409, -0.1839, 0.1384, -0.0498, 0.0103, -0.0012, 8e-05, -2e-06, 0.0),
    14: (-0.9525, -0.1967, 0.0964, -0.0426, 0.0158, -0.0044, 0.0009, -0.0001, 7e-06, -2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.777278, 0.736573, 1.546),  # 1
    (13.62441, 0.031636, None),
    (4.156793, 0.18, 1.667),
    (2.323154, 0.415145, None),
    (9.38632, 0.312854, 1.546),  # 5
    (7.304398, 0.164797, None),
    (7.311147, 0.508697, 1.546),
    (92.26655, 0.162901, None),
    (-2.84132, 0.524055, 1.667),
    (-3.99298, 0.03, None),  # 10
    (5.494047, 0.654593, 1.546),
    (-1.12273, 0.206008, None),
    (-1.73815, 0.3, 1.546),
    (1.687765, 0.282739, None),
    (0.0, 0.11, 1.518),  # 15
    (0.0, 0.77, None),  # 16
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

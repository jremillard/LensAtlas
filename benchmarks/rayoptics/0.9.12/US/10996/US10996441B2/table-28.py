"""Miniature camera lens, 7 elements, 4.46 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.0764, 0.0167, -0.0104, 0.00995, -0.0231, 0.0299, -0.0272, 0.0161, -0.00492, 0.000564),
    2: (-10.0747, 0.0325, -0.151, 0.225, -0.343, 0.466, -0.407, 0.211, -0.0582, 0.00639),
    3: (-8.1278, 0.0616, -0.129, 0.118, -0.0752, 0.016, 0.117, -0.173, 0.0962, -0.0197),
    4: (-24.035, -0.0602, -0.0496, 0.297, -0.766, 1.33, -1.5, 1.03, -0.386, 0.0593),
    5: (0.0, -0.0806, -0.00599, 0.363, -1.0, 1.67, -1.85, 1.29, -0.5, 0.0811),
    6: (-1.8182, -0.0222, 0.0121, 0.161, -0.447, 0.616, -0.485, 0.203, -0.0197, -0.00989),
    7: (0.0, -0.0683, 0.0455, -0.375, 1.14, -2.2, 2.7, -2.05, 0.888, -0.17),
    8: (50.0, -0.0435, -0.0515, 0.196, -0.674, 1.2, -1.25, 0.778, -0.261, 0.0357),
    9: (0.0, -0.0436, 0.0158, 0.0987, -0.305, 0.373, -0.287, 0.149, -0.045, 0.00569),
    10: (50.0, -0.0948, -0.0355, 0.22, -0.318, 0.245, -0.118, 0.0375, -0.00726, 0.000637),
    11: (-1.898, 0.0205, -0.206, 0.295, -0.286, 0.185, -0.0783, 0.0207, -0.00304, 0.000187),
    12: (0.0, 0.105, -0.119, 0.0663, -0.0288, 0.00979, -0.00241, 0.000393, -3.66e-05, 1.45e-06),
    13: (-3.2293, -0.432, 0.374, -0.238, 0.104, -0.0299, 0.0055, -0.000627, 4.03e-05, -1.12e-06),
    14: (-4.2473, -0.205, 0.149, -0.0785, 0.0281, -0.00668, 0.00104, -0.000103, 5.84e-06, -1.45e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9062, 0.4472, 1.54),  # 1
    (2.1872, 0.1032, None),
    (2.0269, 0.5384, 1.55),
    (13.2605, 0.03, None),
    (9.4932, 0.21, 1.67),  # 5
    (3.7084, 0.441, None),
    (76.4369, 0.3617, 1.55),
    (-18.9852, 0.2897, None),
    (-7.8748, 0.3, 1.67),
    (-28.2589, 0.2137, None),  # 10
    (3.1957, 0.6285, 1.55),
    (36.0535, 0.3112, None),
    (1.5668, 0.3167, 1.54),
    (0.9219, 0.8031, None),
    (0.0, 0.2495, 1.52),  # 15
    (0.0, 0.106, None),  # 16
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

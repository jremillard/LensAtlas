"""Miniature camera lens, 6 elements, 3.869 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (1.5181, 0.025745, -0.32563, 2.484, -10.024, 24.751, -38.057, 35.69, -18.702, 4.2176),
    2: (-5.774, -0.10855, 0.66776, -1.1817, -3.3447, 26.779, -73.169, 105.04, -79.042, 24.765),
    3: (-14.979, -0.19944, 0.53426, -3.1174, 13.106, -40.628, 82.071, -101.87, 70.783, -20.965),
    4: (-24.914, -0.077183, -0.39005, 0.71005, -0.036502, -7.3514, 24.437, -36.837, 28.2, -8.837),
    5: (-220.34, -0.28546, -0.45708, 2.7092, -9.6024, 20.912, -30.522, 32.075, -22.252, 7.0286),
    6: (-205.61, -0.66863, 1.7529, -7.7133, 16.22, -8.5195, -22.567, 42.765, -28.844, 7.1765),
    7: (8.2873, -0.34829, 0.10425, 2.1718, -17.731, 63.395, -118.34, 120.27, -63.049, 13.372),
    8: (5.1622, -0.19732, 0.47224, -1.1019, 1.6454, -1.5003, 0.82413, -0.26208, 0.043642, -0.0028649),
    9: (19.398, -0.20832, 0.65165, -1.6271, 2.3787, -2.097, 1.1596, -0.39813, 0.078113, -0.0067197),
    10: (-4.4805, -0.080708, -0.12101, 0.47488, -0.70115, 0.52898, -0.1767, 0.0015215, 0.013378, -0.0023381),
    11: (-3.6854, -0.18562, -0.011761, 0.15608, -0.16649, 0.097604, -0.035057, 0.0075127, -0.00086409, 4.0157e-05),
    12: (-2.7501, -0.23417, 0.20761, -0.13981, 0.069722, -0.024703, 0.0059369, -0.0009139, 8.11e-05, -3.1458e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.935, 0.457, 1.5462),  # 1
    (2.485, 0.161, None),
    (1.971, 0.231, 1.6682),
    (1.879, 0.2, None),
    (5.411, 0.35, 1.5462),  # 5
    (5.287, 0.083, None),
    (-3.785, 0.689, 1.6682),
    (-36.817, 0.006, None),
    (7.794, 0.765, 1.5462),
    (-1.107, 0.463, None),  # 10
    (2.093, 0.277, 1.5462),
    (0.88, 0.48, None),
    (0.0, 0.21, 1.5187),
    (0.0, 1.339, None),  # 14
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

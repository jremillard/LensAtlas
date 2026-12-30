"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-3.5658, -0.0001, 0.0048, -0.0338, 0.0058, 0.0258, -0.024, 0.0087, -0.0012),
    2: (-8.9286, -0.0617, -0.0072, 0.019, 0.0308, -0.0458, 0.0196, -0.0029, 0.0),
    3: (-2.4366, -0.118, 0.178, -0.2127, 0.3039, -0.2613, 0.1138, -0.0182, -0.0012),
    4: (100.0, -0.0932, 0.2737, -0.6752, 1.2227, -1.4655, 1.1, -0.4621, 0.0813),
    5: (0.0, -0.1401, 0.3995, -0.8103, 1.2941, -1.4787, 1.1095, -0.4775, 0.0877),
    6: (4.6754, -0.0913, 0.2084, -0.3503, 0.3957, -0.2854, 0.067, 0.0558, -0.0336),
    7: (0.0, -0.1191, 0.1586, -0.5241, 1.0591, -1.4826, 1.3333, -0.7155, 0.1765),
    8: (0.0, -0.2012, 0.3026, -0.6033, 0.8015, -0.7547, 0.4799, -0.1903, 0.0367),
    9: (-18.968, -0.0705, -0.017, 0.0854, -0.095, 0.0372, 0.0031, -0.007, 0.0016),
    10: (-15.615, -0.0761, -0.0114, 0.0715, -0.083, 0.0509, -0.0182, 0.0035, -0.0003),
    11: (0.0, -0.0083, -0.0355, 0.0253, -0.0245, 0.0145, -0.0045, 0.0007, -5e-05),
    12: (-1.1609, 0.1552, -0.1513, 0.1068, -0.0571, 0.0215, -0.005, 0.0006, -3e-05),
    13: (-4.7786, -0.1272, -0.0055, 0.0492, -0.0232, 0.0053, -0.0007, 4e-05, -1e-06),
    14: (-8.9618, -0.1184, 0.0565, -0.0195, 0.0048, -0.0009, 0.0001, -6e-06, 2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.002076, 0.290476, 1.546),  # 1
    (1.735025, 0.046207, None),
    (1.510849, 0.69189, 1.546),
    (25.17448, 0.050782, None),
    (6.622812, 0.20331, 1.679),  # 5
    (2.690882, 0.397038, None),
    (404.2399, 0.304853, 1.646),
    (26.39909, 0.238795, None),
    (2.030671, 0.231034, 1.646),
    (2.049104, 0.337714, None),  # 10
    (9.000096, 0.577572, 1.546),
    (-1.67925, 0.339723, None),
    (-3.83664, 0.33269, 1.546),
    (1.71, 0.146102, None),
    (0.0, 0.11, 1.5187),  # 15
    (0.0, 0.603297, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

"""Zoom lens, 6 elements, 36.0953 to 191.8467 mm, f/4.16 to 11.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d11, d13
    1: (2.397, 3.725, 15.458, 0.7206, 6.104016),
    2: (4.106, 3.8396, 14.3351, 0.77, 8.138163),
    3: (13.9912, 4.053, 7.7076, 1.5085, 25.71492),
    4: (23.2694, 4.1211, 0.777, 1.7211, 104.1294),
    5: (23.5902, 4.1261, 0.4209, 1.7256, 115.8535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.65833e-05, -1.9462e-07, -5.13473e-11, 3.89547e-13),
    4: (0.0, -5.54226e-05, -1.65789e-07, 3.92617e-10, -5.31348e-14),
    6: (0.0, -6.8108e-05, -7.8752e-07, 9.53367e-10, -2.14046e-10),
    8: (0.0, -3.10912e-05, 6.01313e-08, 8.56866e-09, 4.02819e-11),
    9: (0.0, 1.90132e-06, 4.04817e-07, 4.64082e-10, 0.0),
    10: (0.0, 2.6024e-05, -1.09329e-06, 5.61238e-09, -4.14424e-11),
    12: (0.0, -9.5524e-06, 9.07038e-07, -2.14588e-09, 5.94011e-12),
}  # fmt: skip


def rows(d4, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (44.91466, 3.0, 1.603),  # 1
        (-32.63899, 0.1, None),
        (-35.96943, 1.85, 1.6935),
        (134.90427, d4, None),
        (0.0, 0.7, None),  # 5
        (17.90907, 3.0, 1.7552),
        (13.84165, d7, None),
        (483.19873, 5.304227, 1.497),
        (-11.42565, d9, None),
        (-14.69252, 2.43, 1.84666),  # 10
        (-12.69256, d11, None),
        (-13.97029, 1.65, 1.755),
        (536.05322, d13, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

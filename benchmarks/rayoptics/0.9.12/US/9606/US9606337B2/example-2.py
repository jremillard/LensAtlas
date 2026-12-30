"""Zoom lens, 31 elements, 8.69 to 895.58 mm, f/1.76 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (2.1062, 291.3621, 1.2197, 3.5802),
    2: (178.0467, 38.9988, 7.1626, 74.0602),
    3: (184.5595, 3.9233, 1.2218, 108.5638),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.3617401e-06, 2.1211905e-11, -8.7707146e-14, 4.1075859e-16),
    22: (0.0, 6.8856999e-08, 5.4670539e-12, 4.8525628e-15, -1.8961447e-18),
    26: (0.0, -2.8066697e-07, -3.1663334e-12, 4.6640532e-15, -1.6978421e-18),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 60: radius (0 is flat), thickness, index."""
    return [
        (1621.8264, 4.4, 1.834),  # 1
        (321.1166, 2.3074, None),
        (319.8571, 24.6282, 1.43387),
        (-846.0399, 27.3529, None),
        (351.3661, 20.065, 1.43387),  # 5
        (-1402.9128, 0.12, None),
        (233.6545, 20.0438, 1.43387),
        (1255.5213, 2.0341, None),
        (192.7395, 13.1724, 1.43875),
        (363.0563, d10, None),  # 10
        (-2777777.9346, 2.8, 1.90366),
        (98.7837, 4.9567, None),
        (-102.1714, 1.7, 2.001),
        (66.3514, 5.8916, None),
        (-81.8572, 1.7, 1.95375),  # 15
        (72.4934, 6.6056, 1.80809),
        (-121.1396, 0.12, None),
        (188.8503, 10.251, 1.80809),
        (-39.5623, 1.7, 1.816),
        (753.8351, d20, None),  # 20
        (268.1342, 9.0636, 1.59282),
        (-186.958, d22, None),
        (116.3677, 15.0601, 1.43875),
        (-135.2846, 2.0, 1.5927),
        (-288.4689, 0.12, None),  # 25
        (210.0268, 8.6054, 1.43875),
        (-250.1556, 0.12, None),
        (168.6619, 2.0, 1.8),
        (73.2023, 12.5372, 1.43875),
        (-456.7046, d30, None),  # 30
        (0.0, 5.0115, None),
        (-84.0203, 1.5, 1.7725),
        (61.911, 0.12, None),
        (46.2228, 4.5175, 1.80518),
        (211.3971, 1.83, None),  # 35
        (-177.3816, 1.5, 1.48749),
        (125.6004, 7.2756, None),
        (-114.0392, 1.8, 1.804),
        (63.0729, 6.24, 1.80518),
        (-105.3906, 1.9324, None),  # 40
        (-46.7551, 2.175, 2.001),
        (492.1494, 6.8481, 1.51823),
        (-38.088, 0.12, None),
        (344.0131, 18.2262, 1.5927),
        (-192.6033, 6.7109, None),  # 45
        (654.7236, 9.9919, 1.68893),
        (-87.516, 0.12, None),
        (201.4706, 7.2349, 1.91082),
        (45.531, 0.191, None),
        (42.6154, 7.8868, 1.51742),  # 50
        (-76.2445, 0.12, None),
        (70.9272, 6.7891, 1.48749),
        (-49.5244, 1.8295, 2.001),
        (-10986903.2517, 3.5616, 1.51823),
        (-79.2918, 0.2498, None),  # 55
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 33.0, 1.60863),
        (0.0, 13.2, 1.51633),
        (0.0, 17.3478, None),  # 60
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

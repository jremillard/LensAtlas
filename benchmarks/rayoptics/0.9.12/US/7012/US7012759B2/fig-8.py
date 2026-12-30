"""Cinema zoom lens with an intermediate image, 33 elements, 7.274 to 2095.406 mm, f/1.45 to 14.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.36  # no value depends on it

POSITIONS = {  # d10, d17, d24, d47, d53, d56, d66
    1: (3.154, 271.009, 2.35, 4.633, 105.364, 1.55, 4.969),
    2: (50.878, 213.056, 12.345, 5.482, 104.868, 1.55, 4.799),
    3: (126.861, 113.646, 35.982, 4.658, 105.482, 1.55, 4.853),
    4: (163.46, 61.255, 51.876, 5.264, 104.798, 1.55, 4.815),
    5: (167.963, 10.607, 97.922, 6.015, 103.775, 1.55, 5.202),
    6: (167.403, 68.828, 40.276, 53.226, 14.725, 43.752, 4.818),
    7: (168.654, 3.277, 104.616, 73.878, 2.05, 35.462, 5.114),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -1.3820532e-07, -2.7133115e-11, -9.2535195e-15, 3.3313103e-18),
    26: (-0.5520119, -1.014836e-06, -5.9646048e-11, -1.3030573e-13, 3.2918363e-16),
}  # fmt: skip


def rows(d10, d17, d24, d47, d53, d56, d66):
    """Surfaces 1 to 66: radius (0 is flat), thickness, index."""
    return [
        (-763.589, 10.0, 1.80099),  # 1
        (408.783, 15.991, None),
        (1218.452, 22.5, 1.49699),
        (-948.218, 0.1, None),
        (4440.119, 19.6, 1.49699),  # 5
        (-478.965, 0.1, None),
        (355.717, 24.3, 1.49699),
        (-1197.673, 0.1, None),
        (168.455, 28.5, 1.49699),
        (686.627, d10, None),  # 10
        (240.261, 2.65, 1.77249),
        (58.196, 12.668, None),
        (307.706, 2.9, 1.77249),
        (100.924, 19.233, None),
        (-70.095, 3.05, 1.77249),  # 15
        (236.075, 14.1, 1.84666),
        (-126.479, d17, None),
        (-420.335, 9.2, 1.49699),
        (-81.355, 0.126, None),
        (155.733, 15.65, 1.49699),  # 20
        (-98.523, 2.75, 1.80099),
        (-285.204, 10.687, None),
        (76.07, 7.9, 1.49699),
        (118.043, d24, None),
        (0.0, 6.8, None),  # 25
        (-35.243, 6.5, 1.60674),
        (55.36, 0.106, None),
        (55.9, 4.05, 1.75519),
        (155.439, 4.934, None),
        (-63.039, 5.05, 1.80518),  # 30
        (-39.609, 2.24, None),
        (56.818, 10.9, 1.45599),
        (-43.388, 2.15, 1.80099),
        (-61.503, 2.158, None),
        (107.501, 2.1, 1.80099),  # 35
        (29.896, 11.6, 1.49699),
        (166.103, 78.89, None),
        (59.002, 9.67, 1.83741),
        (-405.826, 20.924, None),
        (-22.134, 19.75, 1.80099),  # 40
        (-33.299, 5.803, None),
        (-129.563, 12.646, 1.49699),
        (-52.914, 0.152, None),
        (59.828, 5.419, 1.49699),
        (-209.08, 0.1, None),  # 45
        (37.693, 6.143, 1.74099),
        (177.702, d47, None),
        (-106.846, 1.6, 1.8348),
        (21.576, 6.448, None),
        (-27.697, 6.65, 1.80099),  # 50
        (7367.26, 0.829, None),
        (129.249, 5.126, 1.84583),
        (-46.358, d53, None),
        (538.505, 1.5, 1.80099),
        (95.344, 11.395, 1.603),  # 55
        (-60.65, d56, None),
        (87.009, 5.185, 1.48749),
        (-165.647, 1.434, None),
        (-85.357, 1.5, 1.80518),
        (-1236.715, 0.1, None),  # 60
        (50.007, 7.563, 1.69472),
        (549.061, 18.0, None),
        (0.0, 13.537, 1.51633),
        (0.0, 2.051, None),
        (0.0, 33.841, 1.60859),  # 65
        (0.0, d66, None),  # 66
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))

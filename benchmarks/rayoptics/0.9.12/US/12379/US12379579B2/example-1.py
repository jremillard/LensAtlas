"""Wide projection zoom with an intermediate image, 7.24 to 7.75 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1066.0  # of the object

POSITIONS = {  # d30, d36, d45, d51, d53
    1: (64.3935, 2.0, 12.4726, 15.32, 1.01329),
    2: (61.5954, 4.7981, 12.344, 15.4484, 1.02242),
    3: (58.4105, 7.9829, 12.1423, 15.6501, 1.02517),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -7.25014e-06, -1.1522e-06, 2.72823e-08, -4.98172e-11, -3.06439e-12, 5.81613e-15, 4.07487e-16, -2.69504e-18),
    2: (-1.22715, 1.40108e-05, -2.62157e-06, 7.38521e-09, 2.804e-10, 2.43598e-14, -1.40378e-14, -2.03884e-16, 1.80622e-18),
    9: (0.0, 0.0, 2.14919e-05, 0.0, 2.07809e-07, 0.0, -7.30054e-10, 0.0, 8.85358e-13),
    10: (0.0, 0.0, 2.81203e-05, 0.0, 1.62721e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (97.6935, 10.0, 1.5094),  # 1
        (31.3677, 22.1805, None),
        (54.4517, 3.5, 1.8042),
        (36.7411, 10.2298, None),
        (60.0394, 2.5, 1.7433),  # 5
        (26.0988, 16.0371, None),
        (-348.0609, 27.9902, 1.5927),
        (1289.1489, 2.7202, None),
        (-16.4419, 3.1367, 1.58699),
        (-17.8781, 0.2, None),  # 10
        (-348.9753, 9.4974, 1.497),
        (-18.7627, 0.2, None),
        (-23.1232, 2.5, 1.86966),
        (-732.2004, 0.4178, None),
        (-346.1698, 10.459, 1.497),  # 15
        (-31.2252, 0.2, None),
        (-192.1244, 7.0344, 1.48749),
        (-59.4723, 0.2, None),
        (-876.8259, 10.0, 1.497),
        (-61.2528, 63.2267, None),  # 20
        (151.5272, 11.9105, 1.92286),
        (-375.299, 0.2, None),
        (45.7714, 12.9281, 1.92286),
        (65.1477, 29.2689, None),
        (-367.2262, 3.0, 1.7725),  # 25
        (50.6642, 9.9811, None),
        (-205.4824, 2.5, 1.6968),
        (98.5583, 19.305, None),
        (-209.6312, 7.759, 1.86966),
        (-55.2168, d30, None),  # 30
        (1308.7874, 5.0158, 1.6968),
        (-53.85, 0.2, None),
        (-54.5777, 1.5, 1.738),
        (-127.9893, 8.9916, None),
        (204.5815, 3.582, 1.59282),  # 35
        (-192.8706, d36, None),
        (27.8499, 8.3754, 1.5927),
        (-188.2248, 0.2, None),
        (0.0, 0.7408, None),
        (-206.4608, 2.0, 1.673),  # 40
        (24.1234, 11.4595, None),
        (-31.5675, 2.0, 1.673),
        (64.182, 0.5206, None),
        (80.4521, 6.4649, 1.437),
        (-33.7155, d45, None),  # 45
        (83.0962, 9.6865, 1.497),
        (-63.7808, 3.0565, None),
        (45.5115, 2.5, 1.62299),
        (37.0091, 5.3362, None),
        (44.3103, 12.3513, 1.437),  # 50
        (-149.3589, d51, None),
        (0.0, 41.75, 1.5168),
        (0.0, d53, None),  # 53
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))

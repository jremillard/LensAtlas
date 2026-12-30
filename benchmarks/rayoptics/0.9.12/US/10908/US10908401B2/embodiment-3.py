"""Zoom lens, 27 elements, 10.3 to 405.8 mm, f/2.05 to 3.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.52  # no value depends on it

POSITIONS = {  # d10, d16, d20, d23, d28
    1: (1.04, 5.78, 130.87, 4.7, 5.43),
    2: (41.78, 2.64, 76.49, 11.86, 15.06),
    3: (78.49, 3.28, 29.46, 20.99, 15.61),
    4: (118.9, 4.71, 8.03, 15.63, 0.56),
    5: (124.31, 3.06, 17.52, 1.8, 1.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (-10.4816, -1.41939e-06, 1.08503e-10, -4.54085e-14),
}  # fmt: skip


def rows(d10, d16, d20, d23, d28):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (589.841, 3.0, 1.83481),  # 1
        (149.885, 1.3, None),
        (152.351, 15.65, 1.43387),
        (-492.047, 11.23, None),
        (160.592, 10.21, 1.43387),  # 5
        (1087.847, 0.2, None),
        (153.99, 12.42, 1.43387),
        (-2592.277, 0.23, None),
        (108.925, 5.43, 1.43387),
        (153.921, d10, None),  # 10
        (90.881, 1.0, 2.001),
        (21.685, 7.05, None),
        (-43.11, 0.9, 1.7725),
        (73.38, 0.08, None),
        (40.814, 3.56, 1.95906),  # 15
        (114.711, d16, None),
        (138.479, 4.85, 1.8081),
        (-42.915, 1.1, None),
        (-31.971, 1.1, 1.801),
        (-270.762, d20, None),  # 20
        (-52.617, 1.3, 1.71999),
        (79.855, 3.85, 1.84666),
        (2381.914, d23, None),
        (201.6, 4.2, 1.60311),
        (-119.087, 0.2, None),  # 25
        (76.463, 8.25, 1.48749),
        (-63.856, 1.3, 1.84666),
        (-92.933, d28, None),
        (0.0, 1.52, None),
        (63.585, 8.28, 1.497),  # 30
        (-63.649, 1.3, 1.84666),
        (-172.495, 0.17, None),
        (261.323, 3.62, 1.51633),
        (-191.389, 3.0, None),
        (-141.688, 1.3, 1.816),  # 35
        (-372.106, 0.15, None),
        (118.491, 3.89, 1.84666),
        (-238.497, 2.67, None),
        (577.747, 1.3, 1.7725),
        (29.9, 50.0, None),  # 40
        (81.659, 4.45, 1.54814),
        (-70.51, 0.2, None),
        (111.947, 1.2, 1.883),
        (34.882, 3.12, 1.497),
        (62.069, 0.1, None),  # 45
        (37.862, 5.68, 1.43875),
        (-57.727, 1.2, 1.883),
        (-907.191, 1.75, None),
        (37.491, 3.42, 1.51742),
        (109.322, 3.8, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, 8.9, None),  # 53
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
print(json.dumps(out))

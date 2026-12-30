"""Zoom lens, 26 elements, 10.69 to 405.83 mm, f/2.05 to 3.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.53  # no value depends on it

POSITIONS = {  # d10, d16, d20, d23
    1: (0.99, 3.77, 132.16, 4.82),
    2: (42.78, 5.12, 83.5, 10.34),
    3: (80.85, 5.34, 37.6, 17.95),
    4: (117.91, 3.61, 3.5, 16.72),
    5: (123.86, 3.07, 13.0, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    25: (-4.6971, -1.94145e-06, -7.36418e-11, -4.50317e-13),
}  # fmt: skip


def rows(d10, d16, d20, d23):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (603.746, 3.0, 1.83481),  # 1
        (149.343, 1.17, None),
        (151.821, 16.0, 1.43387),
        (-476.51, 11.27, None),
        (162.782, 9.59, 1.43387),  # 5
        (865.034, 0.2, None),
        (151.903, 12.79, 1.43387),
        (-1774.749, 0.19, None),
        (110.181, 5.43, 1.43387),
        (158.632, d10, None),  # 10
        (91.298, 1.0, 2.001),
        (22.069, 6.84, None),
        (-41.298, 0.9, 1.7725),
        (77.269, -0.25, None),
        (41.356, 3.44, 1.95906),  # 15
        (109.19, d16, None),
        (130.634, 6.08, 1.8081),
        (-41.88, 1.14, None),
        (-30.783, 1.1, 1.801),
        (-167.86, d20, None),  # 20
        (-53.487, 1.3, 1.71999),
        (76.831, 3.9, 1.84666),
        (1339.758, d23, None),
        (0.0, 0.0, None),
        (139.965, 2.84, 1.60311),  # 25
        (-452.46, 0.2, None),
        (769.963, 4.64, 1.48749),
        (-84.555, 2.02, None),
        (77.299, 8.45, 1.497),
        (-59.957, 1.3, 1.84666),  # 30
        (281.217, 0.17, None),
        (127.416, 7.7, 1.51633),
        (-58.122, 3.0, None),
        (-167.464, 1.3, 1.816),
        (-387.187, 0.15, None),  # 35
        (77.374, 5.5, 1.84666),
        (-218.627, 2.67, None),
        (-298.344, 1.3, 1.7725),
        (48.888, 50.0, None),
        (63.176, 5.3, 1.54814),  # 40
        (-86.826, 0.2, None),
        (386.522, 1.2, 1.883),
        (61.277, 4.51, 1.497),
        (-148.629, 0.1, None),
        (59.807, 5.76, 1.43875),  # 45
        (-43.398, 1.2, 1.883),
        (100.883, 1.75, None),
        (32.141, 3.85, 1.51742),
        (81.139, 3.8, None),
        (0.0, 33.0, 1.60859),  # 50
        (0.0, 13.2, 1.5168),
        (0.0, 8.89, None),  # 52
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

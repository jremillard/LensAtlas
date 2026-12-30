"""Zoom lens, 26 elements, 10.08 to 382.21 mm, f/2.05 to 3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d16, d20, d23
    1: (0.99, 3.55, 131.62, 5.61),
    2: (125.51, 4.68, 11.81, 1.79),
}


def rows(d10, d16, d20, d23):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (604.994, 3.0, 1.83481),  # 1
        (149.605, 1.37, None),
        (152.779, 15.06, 1.43387),
        (-490.782, 11.11, None),
        (162.818, 9.52, 1.43387),  # 5
        (844.108, 0.2, None),
        (152.252, 12.8, 1.43387),
        (-1696.813, 0.19, None),
        (110.181, 5.34, 1.43387),
        (157.321, d10, None),  # 10
        (89.153, 1.0, 2.001),
        (22.152, 6.81, None),
        (-41.443, 0.9, 1.7725),
        (84.28, -0.11, None),
        (42.826, 3.35, 1.95906),  # 15
        (108.937, d16, None),
        (125.162, 4.96, 1.8081),
        (-41.164, 1.06, None),
        (-31.217, 1.1, 1.801),
        (-218.186, d20, None),  # 20
        (-52.822, 1.3, 1.71999),
        (75.913, 3.92, 1.84666),
        (1339.758, d23, None),
        (0.0, 0.5, None),
        (1967.343, 4.42, 1.60311),  # 25
        (-59.451, 0.2, None),
        (89.398, 5.23, 1.48749),
        (-609.377, 0.5, None),
        (77.882, 1.3, 1.84666),
        (36.248, 7.3, 1.51633),  # 30
        (359.922, 1.99, None),
        (49.875, 2.78, 1.816),
        (82.312, 0.15, None),
        (23.259, 3.22, 1.84666),
        (23.782, 6.09, None),  # 35
        (830.103, 1.3, 1.7725),
        (36.717, 2.6, None),
        (111.095, 2.7, 1.51633),
        (-494.539, 40.0, None),
        (34.087, 6.3, 1.53775),  # 40
        (-88.999, 1.43, None),
        (388.451, 1.2, 1.883),
        (26.069, 4.54, 1.54072),
        (107.307, 0.66, None),
        (72.849, 6.39, 1.51633),  # 45
        (-25.295, 1.2, 1.883),
        (-168.787, 0.17, None),
        (88.24, 3.45, 1.71736),
        (-139.79, 5.28, None),
        (0.0, 33.0, 1.60859),  # 50
        (0.0, 13.2, 1.5168),
        (0.0, 8.9, None),  # 52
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
print(json.dumps(out))

"""Television zoom lens, 32 elements, 6.7733 to 175.6176 mm, f/1.57 to 2.305. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.88241, 160.41129, 3.18156, 13.90669),
    2: (85.23947, 1.8615, 80.37429, 13.89685),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (409.796, 4.3, 1.79992),  # 1
        (122.553, 33.096, None),
        (-511.127, 4.1, 1.76947),
        (1053.577, 11.504, None),
        (-308.931, 3.8, 1.79649),  # 5
        (434.687, 1.0, None),
        (375.977, 13.91, 1.80518),
        (-622.082, 2.241, None),
        (-617.344, 3.6, 1.80518),
        (1036.877, 1.575, None),  # 10
        (2414.592, 20.526, 1.43875),
        (-168.238, 0.12, None),
        (3861.755, 8.503, 1.43875),
        (-516.264, 35.496, None),
        (274.896, 19.03, 1.43387),  # 15
        (-355.466, 0.12, None),
        (213.309, 3.8, 1.77183),
        (142.283, 1.195, None),
        (150.326, 26.279, 1.43387),
        (-384.117, 0.12, None),  # 20
        (182.792, 14.778, 1.497),
        (9029.022, 0.12, None),
        (136.194, 9.88, 1.497),
        (268.048, d24, None),
        (108.443, 2.0, 1.741),  # 25
        (42.922, 8.619, None),
        (-74.704, 2.0, 1.713),
        (175.582, 4.474, None),
        (-71.629, 2.0, 1.713),
        (81.374, 10.061, 1.80518),  # 30
        (-48.107, 2.0, 1.804),
        (1054.696, d32, None),
        (1635.863, 4.848, 1.43875),
        (-152.765, 0.12, None),
        (467.539, 5.496, 1.43875),  # 35
        (-166.315, 0.12, None),
        (169.723, 2.0, 1.84666),
        (78.225, 10.744, 1.497),
        (-180.843, 0.12, None),
        (117.495, 6.811, 1.497),  # 40
        (-337.82, d41, None),
        (0.0, 7.102, None),
        (-60.13, 2.004, 1.72916),
        (33.54, 6.706, 1.80518),
        (-105.927, 1.93, None),  # 45
        (-44.792, 3.824, 1.80518),
        (-31.922, 4.687, 1.804),
        (279.359, 3.416, None),
        (-117.201, 13.752, 1.717),
        (-48.243, 8.23, None),  # 50
        (232.405, 5.385, 1.883),
        (86.66, 0.205, None),
        (54.773, 9.151, 1.48749),
        (-81.478, 0.384, None),
        (131.72, 5.371, 1.80809),  # 55
        (30.842, 8.335, 1.497),
        (-86.696, 0.131, None),
        (64.297, 8.732, 1.48749),
        (-6927.701, 0.0, None),
        (0.0, 33.0, 1.60859),  # 60
        (0.0, 13.2, 1.51633),
        (0.0, d62, None),  # 62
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

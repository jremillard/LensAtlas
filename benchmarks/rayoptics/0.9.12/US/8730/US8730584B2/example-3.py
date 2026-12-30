"""Zoom lens, 21 elements, 71.4 to 196 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d22, d38
    1: (2.089, 24.923, 5.167, 16.232, 60.30278),
    2: (21.088, 12.762, 11.52, 3.041, 60.304958),
    3: (27.934, 2.0, 15.477, 3.0, 60.304145),
}


def rows(d7, d15, d20, d22, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (150.1075, 2.2, 1.795041),  # 1
        (77.1608, 9.5, 1.49782),
        (756.3684, 0.1, None),
        (82.5453, 8.0, 1.49782),
        (581.7849, 0.0, None),  # 5
        (73.1642, 8.0, 1.49782),
        (427.5813, d7, None),
        (214.3299, 2.0, 1.834807),
        (33.7853, 12.1976, None),
        (-109.238, 2.0, 1.49782),  # 10
        (39.0214, 6.0, 1.84666),
        (220.3271, 4.295, None),
        (-55.0435, 4.0, 1.784723),
        (-31.3217, 2.0, 1.834807),
        (-1128.7256, d15, None),  # 15
        (-4413.9629, 4.0, 1.72342),
        (-90.7104, 0.1, None),
        (74.514, 2.0, 1.80809),
        (42.939, 9.0, 1.603001),
        (-133.3513, d20, None),  # 20
        (-90.0, 2.5, 1.84666),
        (-222.6096, d22, None),
        (0.0, 2.0, None),
        (181.5274, 4.0, 1.49782),
        (-226.9093, 0.1, None),  # 25
        (42.1406, 4.0, 1.49782),
        (81.5898, 17.0, None),
        (-5404.9164, 4.0, 1.72825),
        (-46.9905, 1.6, 1.57957),
        (64.5686, 3.5, None),  # 30
        (1040.803, 1.6, 1.696797),
        (57.6196, 5.0, None),
        (329.9937, 4.5, 1.49782),
        (-56.0769, 1.1857, None),
        (41.0985, 6.0, 1.49782),  # 35
        (-1567.9225, 4.0871, None),
        (-49.0618, 2.0, 1.84666),
        (-109.7403, d38, None),  # 38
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Zoom projection lens for stage lights, 13 elements, 8 to 1 zoom range. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d19, d24
    1: (37.2364, 49.5808, 0.127, 5842.0),
    2: (37.9984, 15.0622, 33.8582, 5842.0),
    3: (28.2194, 1.397, 57.3278, 5842.0),
    4: (0.127, 15.621, 71.1962, 5842.0),
    5: (84.2772, 2.54, 0.127, 5842.0),
    6: (50.546, 2.54, 33.8836, 5842.0),
    7: (27.0764, 2.54, 57.3278, 5842.0),
    8: (0.127, 15.621, 71.1962, 5842.0),
}


def rows(d12, d14, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (81.68894, 12.7, 1.6204),  # 1
        (-81.68894, 7.0866, None),
        (-23.67026, 5.08, 1.7618),
        (0.0, 4.7752, None),
        (0.0, 15.24, 1.6204),  # 5
        (-36.53028, 0.127, None),
        (169.42308, 5.588, 1.7847),
        (79.629, 4.3942, None),
        (563.8292, 9.525, 1.67),
        (-71.6788, 0.254, None),  # 10
        (71.6788, 9.525, 1.67),
        (-563.8292, d12, None),
        (1387.0686, 3.175, 1.7618),
        (62.992, d14, None),
        (101.4222, 8.9408, 1.7847),  # 15
        (-41.9608, 3.048, 1.67),
        (41.9608, 12.192, None),
        (-32.9946, 3.81, 1.7847),
        (-113.919, d19, None),
        (-270.3322, 13.0302, 1.6204),  # 20
        (-101.4222, 0.254, None),
        (0.0, 21.6662, 1.5168),
        (-78.5622, 6.35, 1.7059),
        (-118.8466, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
print(json.dumps(out))

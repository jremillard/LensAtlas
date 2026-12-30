"""Zoom lens, 20 elements, 25.75 to 340.01 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22, d29, d35
    1: (1.5, 42.27, 7.67, 3.9, 37.96504),
    2: (43.54, 17.08, 4.33, 5.9, 64.829611),
    3: (75.55, 3.0, 1.86, 2.0, 76.611309),
}


def rows(d6, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (147.711, 2.8, 1.834),  # 1
        (72.861, 0.1, None),
        (73.688, 9.9, 1.497),
        (-482.747, 0.1, None),
        (62.76, 7.8, 1.497),  # 5
        (269.944, d6, None),
        (51.344, 1.3, 1.834),
        (23.075, 5.37, None),
        (487.625, 1.2, 1.7725),
        (32.613, 2.9, 1.74067),  # 10
        (105.151, 8.03, None),
        (-29.576, 1.3, 1.7725),
        (28.452, 3.5, 1.80518),
        (-131.645, d14, None),
        (28.88, 3.6, 1.5924),  # 15
        (-65.446, 0.1, None),
        (51.099, 3.5, 1.497),
        (-35.322, 1.2, 1.834),
        (-3963.409, 2.0, None),
        (-35.933, 1.2, 1.74382),  # 20
        (20.754, 3.1, 1.801),
        (100.751, d22, None),
        (2126.391, 8.34, 1.53953),
        (-28.862, 1.5, None),
        (60.775, 2.98, 1.618),  # 25
        (-128.808, 0.1, None),
        (27.339, 5.5, 1.48749),
        (-27.389, 1.2, 1.80134),
        (135.247, d29, None),
        (-78.068, 1.2, 1.804),  # 30
        (35.962, 1.3, None),
        (-358.272, 1.2, 1.8061),
        (30.495, 0.1, None),
        (27.21, 4.1, 1.6727),
        (-60.523, d35, None),  # 35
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

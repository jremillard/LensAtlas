"""Zoom lens for small film cameras, 11 elements, 12.2 to 34.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.61  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10, d21
    1: (15.1, 0.09, 15.05, 0.8, 8.77),
    2: (10.07, 5.11, 10.03, 5.83, 8.77),
    3: (7.72, 7.23, 7.91, 8.19, 8.77),
    4: (6.14, 8.49, 6.65, 9.76, 8.78),
    5: (3.79, 10.84, 4.3, 12.11, 8.77),
    6: (1.28, 13.36, 1.78, 14.62, 8.77),
    7: (0.02, 14.61, 0.76, 15.65, 8.76),
}


def rows(d2, d6, d8, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (581.26, 1.25, 1.781),  # 1
        (43.68, d2, None),
        (50.39, 4.85, 1.607),
        (-93.22, 0.09, None),
        (21.86, 4.85, 1.607),  # 5
        (52.6, d6, None),
        (-57.22, 0.8, 1.788),
        (20.805, d8, None),
        (24.71, 3.12, 1.487),
        (-48.55, d10, None),  # 10
        (8.075, 1.0, 1.517),
        (5.64, 1.71, 1.518),
        (5.96, 8.1, None),
        (16.0, 1.9, 1.693),
        (-16.0, 3.75, None),  # 15
        (-8.69, 3.4, 1.728),
        (17.9, 2.2, None),
        (-14.44, 1.7, 1.696),
        (-7.9, 0.1, None),
        (33.0, 1.22, 1.696),  # 20
        (-21.6, d21, None),  # 21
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
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
print(json.dumps(out))

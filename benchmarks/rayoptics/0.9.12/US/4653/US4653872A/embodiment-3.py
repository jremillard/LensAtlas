"""Zoom lens, 13 elements, 12.5 to 75 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d15, d22
    1: (1.765, 44.91, 2.136, 20.20782),
    2: (19.495, 21.485, 7.831, 20.206253),
    3: (30.648, 1.625, 16.538, 20.200779),
}


def rows(d5, d10, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (171.794, 1.4, 1.5914),  # 1
        (44.763, 10.5, 1.4911),
        (-166.58, 0.2, None),
        (51.712, 5.0, 1.4911),
        (524.796, d5, None),  # 5
        (64.079, 1.0, 1.4911),
        (18.833, 6.8, None),
        (-31.706, 1.0, 1.4911),
        (14.579, 3.5, 1.5914),
        (31.257, d10, None),  # 10
        (34.936, 5.0, 1.4911),
        (-35.182, 0.1, None),
        (19.512, 9.0, 1.5014),
        (-17.161, 1.0, 1.5914),
        (57.128, d15, None),  # 15
        (-19.28, 1.0, 1.4911),
        (11.647, 11.6, None),
        (108.097, 5.0, 1.4911),
        (-14.194, 0.1, None),
        (25.312, 7.0, 1.4911),  # 20
        (-11.895, 1.0, 1.5914),
        (-88.022, d22, None),  # 22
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

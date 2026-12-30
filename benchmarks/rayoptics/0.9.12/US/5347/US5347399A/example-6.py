"""Zoom lens, 13 elements, 103 to 290 mm, f/4.7 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20, d22
    1: (2.7, 38.34, 5.0, 43.666041),
    2: (15.16, 20.77, 10.11, 43.659856),
    3: (20.25, 2.69, 23.09, 43.660054),
}


def rows(d5, d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (79.586, 6.78, 1.58913),  # 1
        (-205.014, 0.18, None),
        (79.993, 7.25, 1.48749),
        (-139.853, 2.25, 1.80518),
        (349.129, d5, None),  # 5
        (272.731, 6.18, 1.80518),
        (-40.649, 1.35, 1.6968),
        (40.649, 4.18, None),
        (-40.649, 1.35, 1.7725),
        (208.603, d10, None),  # 10
        (61.032, 4.1, 1.62299),
        (-109.079, 0.18, None),
        (36.634, 5.36, 1.48749),
        (-71.424, 1.35, 1.80518),
        (233.914, 41.9, None),  # 15
        (39.419, 2.87, 1.51742),
        (775.356, 1.68, None),
        (-31.075, 1.35, 1.7725),
        (31.075, 4.33, 1.68893),
        (-117.014, d20, None),  # 20
        (-70.0, 1.5, 1.51633),
        (-104.027, d22, None),  # 22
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

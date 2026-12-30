"""Zoom lens, 15 elements, 51.35 to 194.98 mm, f/2.91 to 4.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d27
    1: (2.71, 37.62, 22.24, 39.51169),
    2: (15.69, 24.65, 12.3, 49.64942),
    3: (27.15, 13.17, 6.0, 56.19263),
    4: (32.12, 3.25, 1.0, 66.72489),
}


def rows(d5, d10, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (61.614, 3.0, 1.805),  # 1
        (43.179, 11.8, 1.487),
        (-262.146, 0.2, None),
        (57.758, 3.5, 1.487),
        (84.442, d5, None),  # 5
        (-1317.271, 1.5, 1.804),
        (36.278, 5.516, None),
        (-44.483, 1.5, 1.773),
        (34.734, 5.0, 1.847),
        (-219.127, d10, None),  # 10
        (234.035, 3.35, 1.699),
        (-89.453, 0.2, None),
        (43.887, 6.6, 1.487),
        (-58.165, 1.5, 1.785),
        (117.28, d15, None),  # 15
        (43.796, 4.2, 1.487),
        (1423.188, 0.2, None),
        (25.838, 5.6, 1.487),
        (64.901, 4.495, None),
        (27.729, 2.0, 1.805),  # 20
        (18.696, 8.57, None),
        (72.878, 4.9, 1.487),
        (-31.396, 2.125, None),
        (-23.175, 1.2, 1.804),
        (43.273, 0.571, None),  # 25
        (46.4, 3.9, 1.805),
        (-124.368, d27, None),  # 27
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
print(json.dumps(out))

"""Zoom lens, 11 elements, 39 to 62 mm, f/3.6 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d18, d20
    1: (1.0, 5.469, 14.831, 6.082693),
    2: (6.037, 4.028, 8.572, 13.785277),
    3: (11.986, 3.0, 3.0, 20.386667),
}


def rows(d5, d10, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (30.653, 1.5, 1.84666),  # 1
        (20.233, 4.129, 1.6968),
        (33.821, 0.15, None),
        (21.712, 3.877, 1.6968),
        (48.983, d5, None),  # 5
        (58.111, 1.0, 1.7725),
        (43.938, 1.0, None),
        (-45.915, 1.0, 1.7725),
        (21.858, 1.8, 1.75),
        (82.93, d10, None),  # 10
        (43.53, 1.916, 1.7725),
        (-61.814, 0.15, None),
        (19.737, 2.1, 1.713),
        (117.311, 0.5, None),
        (-66.503, 1.788, 1.80518),  # 15
        (22.313, 2.2, None),
        (60.292, 2.787, 1.67339),
        (-31.22, d18, None),
        (-18.42, 2.5, 1.7725),
        (-59.178, d20, None),  # 20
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
print(json.dumps(out))

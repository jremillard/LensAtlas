"""Zoom lens, 15 elements, 8.500001 to 40.50219 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d13, d26
    1: (0.8827, 7.0833, 12.403, 11.11289),
    2: (7.2859, 2.0313, 11.0524, 11.11265),
    3: (12.6563, 5.1116, 2.6017, 11.11261),
}


def rows(d5, d10, d13, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (71.27, 1.5, 1.80518),  # 1
        (26.71, 9.0, 1.6779),
        (-132.8, 0.1, None),
        (24.0, 5.5, 1.67),
        (88.80826, d5, None),  # 5
        (1089.0, 0.9, 1.6935),
        (11.08, 2.9, None),
        (-37.68, 0.9, 1.6935),
        (17.22, 2.3, 1.80518),
        (139.25799, d10, None),  # 10
        (-15.74, 2.0, 1.65844),
        (17.02, 2.0, 1.80518),
        (119.77414, d13, None),
        (34.95, 3.5, 1.66672),
        (-12.18, 0.8, 1.7552),  # 15
        (-34.65409, 9.0, None),
        (26.57, 2.9, 1.66672),
        (376.2, 1.5, None),
        (17.98, 2.6, 1.66672),
        (67.78, 3.0, None),  # 20
        (-21.42, 3.0, 1.80518),
        (16.76, 2.0, None),
        (79.31, 3.0, 1.62299),
        (-14.12, 0.1, None),
        (12.96, 2.6, 1.62299),  # 25
        (44.08348, d26, None),  # 26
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

"""Zoom lens, 12 elements, 72 to 150 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (1.6, 27.051, 0.3, 39.1927),
    2: (14.289, 13.162, 1.5, 39.06051),
    3: (19.843, 0.3, 8.809, 38.93529),
}


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (62.296, 3.0, 1.7847),  # 1
        (41.37, 12.806, 1.4875),
        (-266.277, 0.3, None),
        (86.478, 4.095, 1.4875),
        (2731.894, d5, None),  # 5
        (-259.053, 2.0, 1.691),
        (65.984, 2.805, None),
        (-71.603, 2.0, 1.7433),
        (24.73, 4.755, 1.8467),
        (72.248, d10, None),  # 10
        (49.336, 2.0, 1.8467),
        (25.951, 6.287, 1.6667),
        (-133.121, d13, None),
        (22.123, 5.381, 1.4875),
        (-684.989, 2.0, 1.8042),  # 15
        (66.251, 29.67, None),
        (-14.503, 2.0, 1.531),
        (-31.216, 0.3, None),
        (120.523, 2.35, 1.8042),
        (-189.269, d20, None),  # 20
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

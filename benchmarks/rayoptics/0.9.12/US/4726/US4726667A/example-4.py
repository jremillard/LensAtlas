"""Zoom lens, 9 elements, 36 to 68.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (43.2, 47.30188),
    2: (19.28, 56.576565),
    3: (2.67, 68.826993),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (79.644, 1.98, 1.834),  # 1
        (29.666, 5.19, None),
        (139.212, 1.88, 1.834),
        (38.301, 3.66, None),
        (37.608, 6.0, 1.80518),  # 5
        (163.449, d6, None),
        (78.378, 3.99, 1.7725),
        (-40.348, 1.38, 1.84666),
        (-78.774, 0.1, None),
        (29.183, 2.98, 1.7859),  # 10
        (73.835, 3.33, None),
        (-99.675, 8.01, 1.58913),
        (-67.765, 1.1, 1.6727),
        (23.94, 5.0, None),
        (-219.971, 3.29, 1.62041),  # 15
        (-29.373, d16, None),  # 16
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

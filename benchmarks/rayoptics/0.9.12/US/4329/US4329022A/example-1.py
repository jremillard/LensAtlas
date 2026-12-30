"""Zoom lens, 10 elements, 100 to 198 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20
    1: (134.13, 146.919969),
    2: (57.39, 179.829044),
    3: (4.09, 224.985918),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (1761.568, 10.51, 1.6228),  # 1
        (-4909.441, 0.4, None),
        (413.75, 9.68, 1.72342),
        (102.351, 40.77, None),
        (-617.581, 14.44, 1.61293),  # 5
        (-204.96, 1.36, None),
        (-265.984, 7.26, 1.7725),
        (128.702, 14.84, None),
        (146.573, 20.24, 1.6668),
        (-837.348, d10, None),  # 10
        (198.573, 12.95, 1.51633),
        (-588.064, 8.06, None),
        (104.194, 13.63, 1.51633),
        (390.064, 0.4, None),
        (96.625, 22.14, 1.51633),  # 15
        (220.726, 11.13, None),
        (-503.407, 15.18, 1.80518),
        (72.823, 7.14, None),
        (292.117, 11.05, 1.62606),
        (-117.764, d20, None),  # 20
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

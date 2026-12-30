"""Zoom lens, 12 elements, 50 to 100 mm, f/4 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d23
    1: (30.935, 6.518, 33.757573),
    2: (21.69, 6.056, 40.369398),
    3: (15.085, 5.644, 46.979116),
    4: (10.133, 5.27, 53.595397),
    5: (6.28, 4.935, 60.203967),
    6: (3.199, 4.628, 66.817756),
}


def rows(d6, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (130.643, 1.8, 1.834),  # 1
        (33.647, 4.56, None),
        (43.314, 1.53, 1.7725),
        (26.035, 2.47, None),
        (27.3, 4.3, 1.80518),  # 5
        (53.398, d6, None),
        (31.774, 3.2, 1.713),
        (-931.695, 6.29, None),
        (22.05, 2.87, 1.734),
        (68.215, 1.0, None),  # 10
        (-116.644, 4.17, 1.80518),
        (19.031, 3.93, None),
        (-24.363, 2.03, 1.713),
        (-26.783, 0.1, None),
        (75.461, 2.5, 1.65844),  # 15
        (-36.642, d16, None),
        (236.392, 1.4, 1.804),
        (24.0, 4.7, 1.5927),
        (-43.608, 4.39, None),
        (-37.027, 1.7, 1.804),  # 20
        (187.481, 0.1, None),
        (36.54, 1.73, 1.5927),
        (50.578, d23, None),  # 23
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))

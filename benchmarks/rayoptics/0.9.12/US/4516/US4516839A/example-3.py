"""Zoom lens, 15 elements, 28.7 to 83 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d18, d24
    1: (44.395, 2.0, 11.553, 37.851516),
    2: (15.837, 4.806, 8.747, 50.658604),
    3: (1.0, 10.553, 3.0, 63.406054),
}


def rows(d7, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (233.239, 4.0, 1.75),  # 1
        (-1472.385, 0.15, None),
        (126.859, 2.5, 1.7725),
        (31.104, 8.8, None),
        (-301.349, 2.1, 1.7725),  # 5
        (57.641, 4.5, 1.80518),
        (163.111, d7, None),
        (89.213, 4.7, 1.7725),
        (-41.917, 1.5, 1.75),
        (89.077, 4.5, 1.66892),  # 10
        (-77.829, 0.15, None),
        (25.625, 3.8, 1.67),
        (92.999, d13, None),
        (181.053, 3.0, 1.7552),
        (-38.021, 1.3, 1.6968),  # 15
        (51.03, 1.8, None),
        (-59.807, 1.2, 1.60311),
        (43.492, d18, None),
        (108.383, 1.2, 1.80741),
        (26.485, 4.5, 1.61272),  # 20
        (-33.088, 0.15, None),
        (41.284, 6.0, 1.67),
        (-15.778, 1.5, 1.7425),
        (54.258, d24, None),  # 24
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

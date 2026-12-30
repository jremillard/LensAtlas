"""Zoom lens, 15 elements, 71.8 to 196.8 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d14, d22, d26
    1: (0.42, 34.272, 20.613, 16.365, 36.733, 49.478522),
    2: (34.752, 17.652, 2.902, 8.537, 44.561, 49.472084),
    3: (42.675, 2.258, 10.373, 6.73, 46.367, 49.459472),
}


def rows(d5, d10, d13, d14, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (98.48, 2.8, 1.80518),  # 1
        (60.49, 6.75, 1.618),
        (200.3, 0.1, None),
        (76.83, 4.8, 1.60311),
        (1153.79, d5, None),  # 5
        (451.02, 1.5, 1.6968),
        (37.87, 4.23, None),
        (-38.81, 1.5, 1.713),
        (63.08, 3.4, 1.84666),
        (-207.38, d10, None),  # 10
        (109.95, 6.0, 1.7725),
        (-23.71, 0.8, 1.85026),
        (-70.59, d13, None),
        (0.0, d14, None),
        (-1254.3, 2.8, 1.6935),  # 15
        (-71.89, 0.12, None),
        (36.34, 4.8, 1.6935),
        (-88.79, 1.5, 1.85026),
        (68.36, 1.02, None),
        (-3113.92, 1.0, 1.7725),  # 20
        (31.17, 3.0, 1.84666),
        (41.54, d22, None),
        (-42.78, 2.0, 1.6727),
        (-59.31, 0.2, None),
        (540.54, 5.0, 1.713),  # 25
        (-76.05, d26, None),  # 26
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

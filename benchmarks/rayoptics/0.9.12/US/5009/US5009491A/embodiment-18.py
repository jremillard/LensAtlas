"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.01 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (28.416, 1.5, 0.2200911),
    2: (13.801, 9.56, 0.2200132),
    3: (1.2, 29.517, 0.2197351),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (84.791, 1.2, 1.7725),  # 1
        (39.747, 2.0, None),
        (-59.939, 1.2, 1.7725),
        (23.769, 2.8, 1.84666),
        (89.451, d5, None),  # 5
        (108.655, 1.1, 1.84666),
        (21.405, 4.7, 1.7725),
        (-59.355, 0.1, None),
        (39.65, 2.7, 1.7725),
        (-192.614, d10, None),  # 10
        (0.0, 1.5, None),
        (11.617, 5.0, 1.7725),
        (14.318, 2.8, None),
        (-57.357, 1.6, 1.7569),
        (9.926, 2.3, None),  # 15
        (-346.548, 1.9, 1.7725),
        (-19.027, 0.1, None),
        (19.029, 2.6, 1.7725),
        (-31.627, 1.5, None),
        (0.0, 8.5, 1.45851),  # 20
        (0.0, d21, None),  # 21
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

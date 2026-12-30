"""Zoom lens, 9 elements, 39 to 62 mm, f/3.6 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d15, d17
    1: (2.5, 6.737, 16.607, 6.382585),
    2: (8.34, 4.744, 10.899, 14.084104),
    3: (15.113, 3.0, 6.144, 20.582935),
}


def rows(d4, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (25.381, 1.5, 1.84666),  # 1
        (18.744, 1.2, None),
        (19.027, 7.5, 1.6968),
        (52.853, d4, None),
        (-48.477, 1.3, 1.7725),  # 5
        (23.059, 2.0, 1.75),
        (67.373, d7, None),
        (36.842, 1.916, 1.7725),
        (-58.631, 0.5, None),
        (18.67, 2.1, 1.713),  # 10
        (128.442, 0.5, None),
        (-51.64, 1.788, 1.80518),
        (20.053, 2.156, None),
        (131.077, 3.115, 1.67339),
        (-24.762, d15, None),  # 15
        (-23.062, 2.5, 1.7725),
        (-97.507, d17, None),  # 17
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

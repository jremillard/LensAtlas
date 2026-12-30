"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (11.007, 2.8, 1.6, 2.0, 0.650311),
    2: (5.196, 8.611, 1.477, 2.123, 0.649884),
    3: (1.0, 12.807, 1.753, 1.847, 0.649302),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (26.737, 1.3, 1.84666),  # 1
        (17.165, 1.3, None),
        (19.729, 3.95, 1.713),
        (-129.683, d4, None),
        (-57.733, 1.0, 1.713),  # 5
        (9.296, 1.7, None),
        (9.837, 2.4, 1.84666),
        (12.555, d8, None),
        (0.0, d9, None),
        (-75.036, 2.1, 1.7725),  # 10
        (-16.68, 0.1, None),
        (8.824, 2.9, 1.7725),
        (-142.727, 0.5, None),
        (-31.305, 3.9, 1.80518),
        (6.935, 1.1, None),  # 15
        (17.8, 2.8, 1.78831),
        (-19.209, d17, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

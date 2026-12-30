"""Zoom lens, 10 elements, 28.7 to 82.9 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19
    1: (0.95, 25.76, 5.96, 33.661066),
    2: (15.72, 10.53, 11.17, 38.833918),
    3: (32.53, 1.5, 30.26, 30.629633),
}


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (65.298, 1.5, 1.80518),  # 1
        (46.101, 6.5, 1.7425),
        (288.388, d3, None),
        (95.054, 1.0, 1.801),
        (17.014, 7.5, None),  # 5
        (-178.026, 0.8, 1.801),
        (100.496, 1.44, None),
        (28.897, 3.0, 1.80518),
        (59.98, d9, None),
        (25.055, 2.55, 1.7425),  # 10
        (-126.952, 2.0, None),
        (19.625, 2.0, 1.6405),
        (35.451, 1.9, None),
        (-65.234, 4.49, 1.80741),
        (17.383, 2.68, None),  # 15
        (58.444, 3.16, 1.618),
        (-30.237, d17, None),
        (-277.984, 2.0, 1.80518),
        (-116.391, d19, None),  # 19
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

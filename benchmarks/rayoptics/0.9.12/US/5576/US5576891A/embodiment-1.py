"""Zoom lens, 7 elements, 39.176 to 102.043 mm, f/4.6 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (17.0, 7.229472),
    2: (8.05, 32.84589),
    3: (2.5, 74.222675),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.783, 2.08, 1.73011),  # 1
        (39.742, 3.2, None),
        (-14.985, 1.5, 1.883),
        (21.145, 0.11, None),
        (21.804, 5.0, 1.60053),  # 5
        (-14.639, 0.14, None),
        (34.234, 3.47, 1.48749),
        (-23.199, 0.5, None),
        (0.0, d9, None),
        (-43.387, 3.07, 1.8331),  # 10
        (-18.838, 2.1, None),
        (-16.695, 1.5, 1.82123),
        (-160.834, 3.59, None),
        (-16.807, 1.5, 1.48749),
        (-35.368, d15, None),  # 15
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

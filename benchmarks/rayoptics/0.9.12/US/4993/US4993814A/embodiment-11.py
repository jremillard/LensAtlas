"""Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (30.531, 0.01, 14.90799),
    2: (16.921, 3.906, 14.90794),
    3: (1.9, 14.184, 14.90762),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (30.507, 1.6, 1.713),  # 1
        (12.425, 4.0, None),
        (-135.711, 1.6, 1.713),
        (20.515, 1.2, None),
        (18.087, 3.4, 1.70055),  # 5
        (137.785, d6, None),
        (0.0, 1.0, None),
        (13.383, 3.3, 1.72),
        (-41.02, 2.0, None),
        (-16.304, 3.8, 1.7552),  # 10
        (12.922, 1.2, None),
        (26.506, 3.9, 1.781),
        (-17.226, d13, None),
        (0.0, 15.168, 1.5168),
        (0.0, d15, None),  # 15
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

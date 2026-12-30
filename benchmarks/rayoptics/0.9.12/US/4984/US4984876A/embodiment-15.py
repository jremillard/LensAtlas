"""Zoom lens, 8 elements, 25 to 12.3 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.61  # no value depends on it

POSITIONS = {  # d3, d6, d17
    1: (15.027, 2.9, 1.281833),
    2: (8.862, 12.67, 1.281682),
    3: (1.5, 18.41, 1.281635),
}


def rows(d3, d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (37.41, 1.3, 1.80518),  # 1
        (20.361, 3.8, 1.691),
        (-218.664, d3, None),
        (-39.715, 1.0, 1.6975),
        (8.436, 2.9, 1.80518),  # 5
        (18.078, d6, None),
        (0.0, 1.5, None),
        (94.84, 2.1, 1.7725),
        (-27.124, 0.1, None),
        (9.372, 2.9, 1.7725),  # 10
        (956.7, 0.5, None),
        (-42.35, 3.9, 1.80518),
        (7.258, 1.4, None),
        (39.904, 3.4, 1.78831),
        (-14.918, 2.0, None),  # 15
        (0.0, 8.6, 1.5168),
        (0.0, d17, None),  # 17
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

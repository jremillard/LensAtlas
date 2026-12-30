"""Zoom lens, 8 elements, 29.02 to 54.85 mm, f/3.8 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.17, 3.221138),
    2: (7.55, 13.976757),
    3: (3.4, 28.972967),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (21.639, 2.6, 1.5927),  # 1
        (48.912, 2.8, None),
        (-22.037, 0.8, 1.834),
        (55.905, 3.0, None),
        (23.832, 4.5, 1.8061),  # 5
        (9.95, 4.1, 1.61272),
        (-44.581, 0.1, None),
        (29.104, 2.5, 1.61272),
        (-29.104, d9, None),
        (-39.664, 3.0, 1.54814),  # 10
        (-20.129, 0.5, None),
        (-66.333, 0.8, 1.713),
        (255.812, 6.3, None),
        (-12.297, 1.0, 1.713),
        (-42.017, d15, None),  # 15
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

"""Zoom lens, 8 elements, 39.16 to 104.74 mm, f/4.13 to 8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (21.83, 12.46, 19.628988),
    2: (14.53, 11.08, 27.341784),
    3: (0.8, 6.64, 66.496773),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-141.207, 1.35, 1.7859),  # 1
        (21.077, 2.53, None),
        (24.944, 3.2, 1.80518),
        (76.172, d4, None),
        (44.548, 2.7, 1.48749),  # 5
        (-44.548, 0.15, None),
        (16.7, 4.8, 1.48749),
        (76.076, 0.77, None),
        (-59.744, 5.86, 1.84666),
        (19.546, 0.44, None),  # 10
        (31.964, 3.46, 1.69895),
        (-31.964, d12, None),
        (-32.895, 2.5, 1.74077),
        (-21.063, 5.91, None),
        (-16.85, 1.2, 1.713),  # 15
        (-71.379, d16, None),  # 16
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

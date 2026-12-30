"""Zoom lens, 9 elements, 51.5 to 97.5 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (3.5, 12.744, 13.699, 36.774763),
    2: (14.2, 7.42, 9.532, 46.265288),
    3: (28.5, 2.5, 1.5, 59.217148),
}


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (54.334, 1.2, 1.80518),  # 1
        (36.634, 1.0, None),
        (35.196, 4.3, 1.618),
        (1061.153, d4, None),
        (-46.055, 1.0, 1.618),  # 5
        (-271.248, 1.2, None),
        (-36.145, 1.0, 1.5168),
        (27.752, 0.2, None),
        (26.857, 1.8, 1.80518),
        (47.237, d10, None),  # 10
        (442.691, 2.5, 1.67),
        (-43.827, 0.1, None),
        (40.728, 5.0, 1.62135),
        (-26.438, 1.0, None),
        (-23.808, 1.2, 1.80518),  # 15
        (-56.837, d16, None),
        (40.541, 2.0, 1.4952),
        (23.188, d18, None),  # 18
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

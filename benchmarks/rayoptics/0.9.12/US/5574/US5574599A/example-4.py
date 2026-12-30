"""Zoom lens, 9 elements, 39.13 to 104.75 mm, f/4.14 to 8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d17
    1: (22.49, 10.27, 19.743402),
    2: (14.28, 10.18, 25.755636),
    3: (0.8, 6.52, 63.153428),
}


def rows(d4, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-137.67, 1.35, 1.79952),  # 1
        (22.27, 2.78, None),
        (26.333, 3.2, 1.80518),
        (79.737, d4, None),
        (30.649, 2.8, 1.51633),  # 5
        (-62.659, 0.15, None),
        (19.637, 3.8, 1.51633),
        (151.584, 0.65, None),
        (-59.244, 6.5, 1.80518),
        (20.064, 0.53, None),  # 10
        (36.108, 3.69, 1.68893),
        (-36.108, d12, None),
        (-59.123, 2.5, 1.51633),
        (-21.628, 5.29, None),
        (-16.174, 1.1, 1.713),  # 15
        (59.696, 2.7, 1.6668),
        (-87.613, d17, None),  # 17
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

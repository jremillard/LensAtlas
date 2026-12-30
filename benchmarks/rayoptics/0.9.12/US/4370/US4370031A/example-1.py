"""Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (89.98, 103.921298),
    2: (29.44, 125.824744),
    3: (1.58, 143.348687),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (106.447, 5.13, 1.72342),  # 1
        (59.204, 24.44, None),
        (-275.618, 4.36, 1.51633),
        (258.402, 1.92, None),
        (92.544, 8.72, 1.7552),  # 5
        (176.241, d6, None),
        (127.664, 7.07, 1.6968),
        (-1858.91, 0.26, None),
        (61.033, 8.45, 1.6968),
        (189.998, 5.9, None),  # 10
        (74.301, 8.13, 1.60311),
        (115.788, 2.55, None),
        (1619.31, 6.71, 1.80518),
        (43.638, 15.98, None),
        (269.518, 7.07, 1.63636),  # 15
        (-122.982, d16, None),  # 16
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

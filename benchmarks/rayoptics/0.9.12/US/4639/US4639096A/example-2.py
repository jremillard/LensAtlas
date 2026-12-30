"""Zoom lens, 16 elements, 100 to 300 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (2.49, 34.69, 26.27, 98.054783),
    2: (26.08, 19.1, 18.74, 125.24846),
    3: (44.61, 1.3, 18.36, 146.720831),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (89.16, 3.0, 1.80518),  # 1
        (58.75, 9.0, 1.51633),
        (-349.68, 0.2, None),
        (167.47, 3.5, 1.48749),
        (462.4, d5, None),  # 5
        (-264.41, 1.0, 1.72),
        (32.86, 3.6, 1.84666),
        (68.29, 5.26, None),
        (-56.21, 5.0, 1.834),
        (-25.57, 1.0, 1.7725),  # 10
        (527.75, d11, None),
        (1254.01, 7.03, 1.53996),
        (-32.93, 3.18, 1.84666),
        (-62.4, 0.13, None),
        (108.31, 4.38, 1.57309),  # 15
        (-141.91, d16, None),
        (62.9, 6.0, 1.57501),
        (-87.67, 2.0, 1.66755),
        (54.82, 3.49, None),
        (-136.05, 4.0, 1.7725),  # 20
        (-73.19, 25.91, None),
        (-38.46, 3.0, 1.7725),
        (-42.25, 0.1, None),
        (67.31, 5.5, 1.64),
        (-89.08, 3.0, 1.51742),  # 25
        (51.59, d26, None),  # 26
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

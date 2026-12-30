"""Zoom lens, 14 elements, 1 to 7.6 mm, f/1.4 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.11, 2.44, 0.27, 0.947845),
    2: (1.79, 0.37, 0.66, 0.94948),
    3: (2.39, 0.36, 0.08, 0.933218),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (10.18, 0.16, 1.80518),  # 1
        (3.7, 0.66, 1.60311),
        (-9.65, 0.01, None),
        (3.08, 0.39, 1.6968),
        (8.62, d5, None),  # 5
        (13.66, 0.08, 1.7725),
        (1.26, 0.35, None),
        (-1.52, 0.07, 1.6968),
        (1.52, 0.24, 1.84666),
        (134.86, d10, None),  # 10
        (-2.55, 0.1, 1.6968),
        (-21.72, d12, None),
        (11.34, 0.49, 1.60311),
        (-2.07, 0.08, None),
        (0.0, 0.17, None),  # 15
        (2.9, 0.44, 1.60311),
        (-8.5, 0.23, None),
        (-2.14, 0.13, 1.80518),
        (-31.91, 0.01, None),
        (2.55, 0.52, 1.58267),  # 20
        (-5.29, 1.37, None),
        (-25.78, 0.08, 1.834),
        (1.46, 0.14, None),
        (6.49, 0.25, 1.49831),
        (-2.36, 0.01, None),  # 25
        (1.52, 0.38, 1.56384),
        (-8.25, 0.42, None),
        (0.0, 0.34, 1.51633),
        (0.0, d29, None),  # 29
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

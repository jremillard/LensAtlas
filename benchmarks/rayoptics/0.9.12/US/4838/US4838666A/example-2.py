"""Zoom lens, 13 elements, 7.21 to 20.38 mm, f/1.8 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.36  # no value depends on it

POSITIONS = {  # d10, d22, d27
    1: (34.06, 0.84, 6.314089),
    2: (19.62, 8.74, 6.31242),
    3: (1.42, 36.89, 6.296018),
}


def rows(d10, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (90.555, 4.5, 1.60311),  # 1
        (783.433, 0.15, None),
        (44.044, 2.5, 1.804),
        (15.56, 8.0, None),
        (-158.601, 3.0, 1.63636),  # 5
        (-39.277, 1.0, None),
        (-79.079, 1.5, 1.83481),
        (19.633, 2.5, None),
        (18.488, 3.28, 1.84666),
        (28.051, d10, None),  # 10
        (44.243, 3.0, 1.80518),
        (-142.33, 0.8, None),
        (0.0, 1.2, None),
        (91.99, 3.0, 1.60311),
        (-91.99, 1.17, None),  # 15
        (-17.877, 2.09, 1.80518),
        (-39.257, 12.38, 1.62606),
        (-28.265, 0.15, None),
        (117.819, 1.41, 1.84666),
        (24.453, 3.41, None),  # 20
        (36.285, 3.5, 1.7725),
        (-36.285, d22, None),
        (24.708, 1.2, 1.80518),
        (15.22, 2.8, 1.51633),
        (3439.828, 14.0, None),  # 25
        (0.0, 5.4, 1.51633),
        (0.0, d27, None),  # 27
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

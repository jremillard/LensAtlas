"""Zoom lens, 9 elements, 10.311 to 26.211 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d8, d10, d24
    1: (1.01, 0.82, 13.17, 1.282597),
    2: (7.69, 1.76, 5.55, 1.310777),
    3: (13.2, 0.8, 1.0, 1.287471),
}


def rows(d4, d8, d10, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (23.68, 1.5, 1.84666),  # 1
        (16.863, 0.28, None),
        (18.133, 4.6, 1.72916),
        (0.0, d4, None),
        (42.405, 0.9, 1.6968),  # 5
        (9.169, 2.59, None),
        (-14.202, 0.8, 1.617),
        (66.699, d8, None),
        (27.136, 1.7, 1.84666),
        (0.0, d10, None),  # 10
        (0.0, 1.8, None),
        (30.385, 2.1, 1.7847),
        (-15.233, 0.35, None),
        (-8.619, 4.55, 1.80518),
        (22.832, 0.07, None),  # 15
        (27.008, 3.4, 1.617),
        (-10.322, 0.15, None),
        (56.56, 2.1, 1.60311),
        (-26.448, 13.8, None),
        (0.0, 1.6, 1.51633),  # 20
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.6, 1.51633),
        (0.0, d24, None),  # 24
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

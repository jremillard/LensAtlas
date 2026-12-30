"""Tele zoom with fixed rear part, 103 to 195.3 mm, F/4.5, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d19
    1: (1.84, 15.22, 50.263916),
    2: (32.89, 8.17, 50.28267),
    3: (46.59, 2.28, 50.278527),
}


def rows(d4, d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (90.61, 2.2, 1.80518),  # 1
        (53.77, 1.3, None),
        (56.01, 7.5, 1.61765),
        (-297.06, d4, None),
        (-3005.24, 1.6, 1.56873),  # 5
        (58.38, 3.37, None),
        (-53.26, 1.6, 1.6968),
        (35.1, 3.7, 1.84666),
        (114.59, d9, None),
        (143.85, 4.7, 1.60311),  # 10
        (-67.73, 0.15, None),
        (54.42, 6.7, 1.56883),
        (-47.86, 1.8, 1.84666),
        (-292.17, 11.5, None),
        (0.0, 42.98, None),  # 15
        (108.23, 3.8, 1.57135),
        (-113.02, 14.15, None),
        (-36.31, 2.5, 1.60311),
        (-216.81, d19, None),  # 19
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

"""Zoom lens, 14 elements, 93.84 to 289.72 mm, f/4.68 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d19, d24
    1: (6.75, 33.56, 0.7, 23.55, 38.815659),
    2: (32.74, 17.34, 16.92, 15.37, 47.008749),
    3: (53.48, 5.14, 29.12, 1.09, 61.284512),
}


def rows(d6, d10, d14, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (391.425, 3.75, 1.51633),  # 1
        (-245.16, 0.15, None),
        (59.937, 2.4, 1.72825),
        (45.47, 0.1, 1.72104),
        (43.258, 7.25, 1.51633),  # 5
        (195.033, d6, None),
        (-77.525, 1.3, 1.806098),
        (29.09, 1.7, None),
        (32.99, 3.6, 1.805181),
        (359.854, d10, None),  # 10
        (0.0, 8.0, None),
        (359.312, 1.3, 1.805181),
        (59.965, 4.7, 1.517417),
        (-37.847, d14, None),
        (238.772, 3.4, 1.51633),  # 15
        (-28.556, 1.3, 1.800999),
        (-167.645, 0.15, None),
        (46.89, 3.25, 1.582673),
        (-102.145, d19, None),
        (-182.411, 1.2, 1.712995),  # 20
        (36.059, 1.84, None),
        (-351.197, 1.2, 1.712995),
        (24.217, 3.1, 1.72825),
        (151.241, d24, None),  # 24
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

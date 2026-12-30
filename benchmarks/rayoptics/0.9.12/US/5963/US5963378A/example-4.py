"""Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 2.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d26, d29
    1: (0.21, 4.67, 1.98, 0.67, 0.6753162),
    2: (3.72, 1.16, 1.33, 1.32, 0.6742654),
    3: (4.71, 0.17, 1.98, 0.67, 0.6789189),
}


def rows(d5, d13, d19, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (12.685, 0.2, 1.84666),  # 1
        (5.675, 0.83, 1.603112),
        (-33.085, 0.03, None),
        (4.668, 0.47, 1.712995),
        (11.792, d5, None),  # 5
        (6.964, 0.1, 1.882997),
        (1.263, 0.47, None),
        (-3.174, 0.1, 1.882997),
        (8.392, 0.12, None),
        (3.188, 0.42, 1.84666),  # 10
        (-3.671, 0.05, None),
        (-2.708, 0.1, 1.772499),
        (-9.576, d13, None),
        (0.0, 0.33, None),
        (8.699, 0.13, 1.603112),  # 15
        (3.003, 0.5, None),
        (3.874, 0.97, 1.60342),
        (-2.061, 0.15, 1.834807),
        (-5.583, d19, None),
        (-4.652, 0.33, 1.51633),  # 20
        (-2.964, 0.03, None),
        (7.735, 0.15, 1.84666),
        (2.649, 0.75, 1.48749),
        (-10.873, 0.02, None),
        (3.494, 0.5, 1.51633),  # 25
        (-29.431, d26, None),
        (0.0, 0.42, 1.51633),
        (0.0, 4.0, 1.60342),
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

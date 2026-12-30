"""Zoom lens, 14 elements, 1 to 19.87 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d29
    1: (0.22, 6.68, 0.47, 2.51, 1.032513),
    2: (5.2, 1.7, 2.24, 0.73, 1.022421),
    3: (6.61, 0.29, 0.39, 2.59, 1.01571),
}


def rows(d6, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.256, 0.29, 1.846659),  # 1
        (7.25, 0.17, None),
        (10.339, 0.71, 1.603112),
        (-66.464, 0.05, None),
        (5.618, 0.91, 1.603112),  # 5
        (65.684, d6, None),
        (11.097, 0.15, 1.882997),
        (1.477, 0.53, None),
        (-2.082, 0.15, 1.804),
        (5.858, 0.21, None),  # 10
        (5.487, 0.44, 1.846659),
        (-5.487, d12, None),
        (0.0, 0.32, None),
        (20.695, 0.64, 1.719995),
        (-5.037, 0.05, None),  # 15
        (6.705, 1.15, 1.719995),
        (-2.398, 0.17, 1.846659),
        (-9.338, d18, None),
        (-3.291, 0.49, 1.846659),
        (-2.033, 0.17, 1.603112),  # 20
        (5.637, d21, None),
        (8.844, 0.74, 1.583126),
        (-4.236, 0.05, None),
        (2.977, 0.15, 1.846659),
        (1.502, 0.02, None),  # 25
        (1.54, 0.98, 1.518229),
        (63.256, 0.49, None),
        (0.0, 1.07, 1.51633),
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

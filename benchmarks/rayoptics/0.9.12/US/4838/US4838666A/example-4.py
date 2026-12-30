"""Zoom lens, 11 elements, 7.21 to 20.38 mm, f/1.8 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d10, d19, d24
    1: (40.64, 1.2, 6.155183),
    2: (24.59, 6.95, 6.154703),
    3: (4.33, 27.45, 6.162544),
}


def rows(d10, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (67.953, 4.0, 1.60311),  # 1
        (609.525, 0.15, None),
        (49.599, 2.3, 1.804),
        (14.829, 7.2, None),
        (-1544.203, 2.7, 1.63636),  # 5
        (-47.568, 0.9, None),
        (-89.419, 1.4, 1.83481),
        (17.48, 1.2, None),
        (17.116, 3.0, 1.84666),
        (31.253, d10, None),  # 10
        (0.0, 1.6, None),
        (49.665, 8.5, 1.79952),
        (-52.207, 1.71, None),
        (-15.641, 13.3, 1.60342),
        (-23.366, 0.15, None),  # 15
        (107.656, 1.4, 1.84666),
        (24.734, 0.3, None),
        (26.927, 5.7, 1.804),
        (-53.577, d19, None),
        (27.067, 1.2, 1.80518),  # 20
        (15.32, 3.4, 1.51633),
        (179.461, 14.0, None),
        (0.0, 5.4, 1.51633),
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

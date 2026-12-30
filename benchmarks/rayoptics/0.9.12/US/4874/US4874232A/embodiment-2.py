"""Zoom lens, 6 elements, 10 to 15.37 mm, f/3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.5  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (0.605, 0.55, 1.836, 2.08409),
    2: (0.467, 1.314, 1.209, 2.08405),
    3: (0.605, 1.946, 0.44, 2.08214),
}


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.1649, None),  # 1
        (0.0, 0.5498, 1.51633),
        (0.0, 1.9241, None),
        (0.0, 0.5498, 1.51633),
        (0.0, 1.7592, None),  # 5
        (0.0, 4.9478, 1.79952),
        (0.0, d7, None),
        (4.9648, 1.6877, 1.51633),
        (13.928, d9, None),
        (0.0, 4.1012, 1.54869),  # 10
        (0.0, 0.6597, None),
        (-4.7383, 0.4398, 1.883),
        (9.337, d13, None),
        (0.0, 1.7097, 1.72916),
        (-10.2677, 0.11, None),  # 15
        (20.7735, 1.3744, 1.72916),
        (-12.0027, 0.11, None),
        (6.5805, 1.6218, 1.72916),
        (-71.5316, 0.5333, 1.84666),
        (12.2617, 1.028, None),  # 20
        (0.0, 5.7724, 1.54869),
        (0.0, d22, None),  # 22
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

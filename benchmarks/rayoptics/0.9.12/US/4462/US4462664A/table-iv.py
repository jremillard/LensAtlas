"""Zoom lens, 14 elements, 51.5 to 195 mm, f/2.9 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (1.0, 46.831, 9.109, 39.09085),
    2: (13.307, 30.407, 4.571, 47.99815),
    3: (22.522, 14.997, 2.208, 56.88722),
    4: (27.537, 2.0, 0.5, 67.03232),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (91.606, 6.157, 1.517),  # 1
        (-204.977, 0.2, None),
        (99.209, 6.256, 1.487),
        (-121.897, 2.0, 1.847),
        (-1311.231, d5, None),  # 5
        (-207.668, 1.5, 1.713),
        (39.369, 4.571, None),
        (-48.686, 2.0, 1.697),
        (39.043, 4.988, 1.847),
        (-564.889, d10, None),  # 10
        (54.481, 5.338, 1.607),
        (-374.746, 0.2, None),
        (77.405, 7.895, 1.581),
        (-36.501, 1.5, 1.847),
        (194.707, d15, None),  # 15
        (26.911, 8.076, 1.525),
        (-1041.865, 9.346, None),
        (52.178, 1.838, 1.559),
        (21.897, 3.425, None),
        (28.087, 5.298, 1.627),  # 20
        (-62.138, 2.562, None),
        (-23.6, 1.5, 1.834),
        (28.021, 0.445, None),
        (28.914, 4.385, 1.619),
        (-118.264, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

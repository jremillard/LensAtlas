"""Zoom lens, 13 elements, 72 to 204.9 mm, f/4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d16, d21, d25
    1: (6.41, 26.79, 2.97, 18.63, 46.49273),
    2: (38.57, 11.71, 18.05, 11.23, 53.91081),
    3: (54.41, 5.94, 23.82, 2.31, 62.8506),
}


def rows(d5, d9, d16, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (156.592, 2.5, 1.80518),  # 1
        (81.673, 5.5, 1.51633),
        (-180.309, 0.2, None),
        (59.077, 3.8, 1.48749),
        (116.654, d5, None),  # 5
        (-63.522, 1.6, 1.804),
        (29.983, 2.5, None),
        (35.776, 3.5, 1.84666),
        (160.174, d9, None),
        (0.0, 5.0, None),  # 10
        (-36.727, 1.8, 1.834),
        (-333.474, 0.5, None),
        (-296.4, 4.5, 1.48749),
        (-30.837, 0.2, None),
        (195.329, 5.0, 1.51112),  # 15
        (-40.915, d16, None),
        (40.212, 6.3, 1.48749),
        (-40.212, 1.6, 1.834),
        (-284.938, 0.2, None),
        (108.141, 3.0, 1.51633),  # 20
        (-165.797, d21, None),
        (-219.549, 2.5, 1.80518),
        (-48.294, 1.2, None),
        (-46.114, 1.8, 1.7725),
        (41.025, d25, None),  # 25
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

"""Zoom lens, 13 elements, 82.2 to 233.6 mm, f/4.6 to 6.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (3.3, 22.097, 19.667, 29.183475),
    2: (26.254, 5.758, 8.83, 53.938218),
    3: (39.244, 1.036, 0.874, 70.676814),
}


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (113.986, 1.7, 1.61293),  # 1
        (53.568, 6.46, 1.4931),
        (-277.902, 0.1, None),
        (51.402, 3.82, 1.4931),
        (313.208, d5, None),  # 5
        (-58.146, 1.83, 1.713),
        (36.289, 1.0, None),
        (29.826, 1.215, 1.51728),
        (48.766, 2.5, None),
        (61.169, 1.215, 1.51728),  # 10
        (29.572, 1.0, None),
        (36.154, 2.75, 1.67339),
        (-598.254, d13, None),
        (0.0, 1.38, None),
        (72.175, 1.3, 1.84666),  # 15
        (25.379, 2.46, None),
        (49.093, 2.84, 1.5168),
        (-82.965, 0.4, None),
        (29.756, 4.55, 1.5168),
        (-40.741, d20, None),  # 20
        (170.677, 1.08, 1.713),
        (22.78, 1.54, None),
        (-161.563, 3.48, 1.67339),
        (-17.326, 1.13, 1.7545),
        (0.0, d25, None),  # 25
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

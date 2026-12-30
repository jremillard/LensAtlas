"""Zoom lens, 13 elements, 51.5 to 145 mm, f/3.2 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d23
    1: (2.0, 37.8, 38.2092),
    2: (5.63, 29.28, 42.90594),
    3: (9.14, 21.5, 47.28418),
    4: (16.17, 2.0, 59.3415),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (154.274, 2.0, 1.805),  # 1
        (60.625, 7.482, 1.603),
        (-166.752, 0.2, None),
        (49.425, 4.711, 1.487),
        (976.009, d5, None),  # 5
        (-111.965, 1.5, 1.834),
        (29.937, 4.683, None),
        (-40.282, 1.5, 1.487),
        (34.267, 4.19, 1.847),
        (-661.409, d10, None),  # 10
        (58.78, 3.37, 1.785),
        (588.325, 0.2, None),
        (40.593, 6.062, 1.518),
        (-38.79, 1.5, 1.805),
        (60.207, 0.2, None),  # 15
        (29.884, 4.661, 1.603),
        (0.0, 15.024, None),
        (47.488, 1.5, 1.834),
        (17.934, 0.309, None),
        (18.509, 5.462, 1.632),  # 20
        (-62.404, 6.267, None),
        (-19.946, 1.5, 1.834),
        (-58.48, d23, None),  # 23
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

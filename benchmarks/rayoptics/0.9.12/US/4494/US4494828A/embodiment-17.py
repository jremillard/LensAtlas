"""Zoom lens, 15 elements, 35.9 to 131.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (0.8, 19.357, 9.5, 51.29974),
    2: (14.519, 9.96, 5.178, 65.01739),
    3: (24.858, 1.0, 3.789, 75.35727),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (148.29, 2.0, 1.80518),  # 1
        (50.0, 8.4, 1.618),
        (-1116.918, 0.15, None),
        (49.222, 5.8, 1.7725),
        (264.28, d5, None),  # 5
        (251.256, 1.2, 1.7725),
        (16.424, 5.4, None),
        (-77.83, 2.8, 1.80518),
        (-24.39, 1.1, 1.7725),
        (66.861, 0.1, None),  # 10
        (29.323, 2.2, 1.80518),
        (99.974, 2.7, None),
        (-29.114, 1.1, 1.5168),
        (-65.39, d14, None),
        (84.052, 2.5, 1.5168),  # 15
        (-61.039, 0.142, None),
        (50.927, 3.5, 1.5168),
        (-48.381, 0.4, None),
        (-40.239, 1.2, 1.80518),
        (-277.612, d20, None),  # 20
        (28.906, 6.025, 1.58267),
        (-75.104, 6.844, None),
        (-41.033, 2.637, 1.834),
        (28.47, 1.933, None),
        (-556.538, 3.052, 1.5168),  # 25
        (-31.915, 0.142, None),
        (49.949, 3.5, 1.5168),
        (-102.528, d28, None),  # 28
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

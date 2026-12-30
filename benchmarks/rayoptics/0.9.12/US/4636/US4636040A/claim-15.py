"""Zoom lens, 14 elements, 35.9 to 102.7 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d26
    1: (1.0, 17.679, 11.781, 50.275231),
    2: (17.474, 7.212, 3.891, 65.537665),
    3: (21.529, 1.5, 1.0, 82.247644),
}


def rows(d5, d13, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-421.934, 1.0, 1.80518),  # 1
        (95.238, 6.0, 1.691),
        (-125.494, 0.15, None),
        (44.007, 3.8, 1.78831),
        (92.826, d5, None),  # 5
        (50.831, 1.2, 1.7545),
        (15.535, 4.348, None),
        (-121.921, 1.2, 1.62135),
        (39.172, 0.5, None),
        (24.167, 2.8, 1.84666),  # 10
        (87.082, 3.0, None),
        (-29.809, 1.2, 1.62135),
        (-279.569, d13, None),
        (137.815, 3.5, 1.5168),
        (-51.858, 0.15, None),  # 15
        (44.253, 3.7, 1.53241),
        (-54.054, 1.2, 1.80518),
        (1432.541, d18, None),
        (25.986, 4.15, 1.60565),
        (177.655, 5.116, None),  # 20
        (-69.722, 4.6, 1.80741),
        (29.064, 2.8, None),
        (-466.446, 3.431, 1.51728),
        (-27.993, 0.2, None),
        (41.201, 5.721, 1.51763),  # 25
        (-470.241, d26, None),  # 26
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

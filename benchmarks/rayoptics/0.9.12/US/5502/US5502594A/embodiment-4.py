"""Zoom lens, 13 elements, 76.499 to 291.999 mm, f/4.71 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d12, d18, d22
    1: (2.43, 2.9542, 53.6639, 24.7698, 44.8033),
    2: (28.6704, 15.5332, 24.2782, 17.4831, 68.8967),
    3: (60.1162, 13.9733, 1.3195, 1.5011, 109.3968),
}


def rows(d5, d9, d12, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (249.519, 2.0, 1.79631),  # 1
        (76.291, 7.5, 1.49782),
        (-357.836, 0.5, None),
        (95.779, 6.0, 1.5186),
        (-564.32, d5, None),  # 5
        (-133.39, 1.7, 1.744),
        (45.598, 1.8, None),
        (38.299, 3.8, 1.64831),
        (404.759, d9, None),
        (-61.368, 1.5, 1.80218),  # 10
        (38.992, 5.0, 1.64831),
        (-82.355, d12, None),
        (148.526, 4.3, 1.76684),
        (-44.204, 1.6, 1.84666),
        (-86.959, 0.2, None),  # 15
        (79.739, 4.5, 1.62041),
        (-38.089, 1.6, 1.80384),
        (-150.489, d18, None),
        (751.594, 3.0, 1.84666),
        (-88.822, 4.3, None),  # 20
        (-97.367, 1.5, 1.80411),
        (36.532, d22, None),  # 22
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

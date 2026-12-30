"""Tele zoom with fixed rear part, 103.8 to 195 mm, F/4.5, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (2.63, 16.47, 49.234995),
    2: (32.34, 8.76, 49.242119),
    3: (44.26, 2.95, 49.241093),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (249.74, 5.0, 1.51633),  # 1
        (-261.21, 0.15, None),
        (140.46, 7.0, 1.618),
        (-190.37, 1.9, 1.80518),
        (2090.85, d5, None),  # 5
        (-489.97, 3.7, 1.84666),
        (-37.52, 1.6, 1.697),
        (58.04, 3.49, None),
        (-38.44, 1.6, 1.57957),
        (368.63, d10, None),  # 10
        (146.61, 4.7, 1.62299),
        (-70.42, 0.15, None),
        (57.97, 6.7, 1.58313),
        (-46.89, 1.8, 1.84666),
        (-255.53, 11.5, None),  # 15
        (0.0, 47.28, None),
        (123.33, 3.8, 1.56732),
        (-86.31, 9.5, None),
        (-37.19, 2.5, 1.60311),
        (-214.3, d20, None),  # 20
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

"""Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (24.105, 35.782303),
    2: (10.386, 43.629998),
    3: (1.0, 53.955137),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (35.217, 1.4, 1.66446),  # 1
        (16.083, 6.1, None),
        (-126.956, 1.2, 1.744),
        (31.519, 1.1, None),
        (25.352, 3.2, 1.70055),  # 5
        (3113.422, d6, None),
        (0.0, 1.0, None),
        (32.814, 2.4, 1.6968),
        (567.46, 0.15, None),
        (15.006, 3.5, 1.60311),  # 10
        (178.383, 2.3, None),
        (-98.916, 4.0, 1.8075),
        (13.055, 2.0, None),
        (36.512, 2.5, 1.60311),
        (-20.0, 1.0, 1.6398),  # 15
        (-31.144, d16, None),  # 16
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

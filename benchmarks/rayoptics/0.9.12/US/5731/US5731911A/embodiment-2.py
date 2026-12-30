"""Reproduction lens, 9 elements, 147.5 to 120.7 mm, f/12.5 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d18
    1: (0.1, 2.11, 40.0, 5.239327),
    2: (16.11, 1.66, 24.45, 4.151999),
}


def rows(d4, d9, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.79, 3.07, 1.6129),  # 1
        (-135.05, 1.23, 1.85),
        (18.75, 1.8, None),
        (0.0, d4, None),
        (20.67, 7.85, 1.4565),  # 5
        (-43.84, 2.74, 1.8467),
        (-85.13, 1.2, None),
        (68.42, 3.0, 1.6968),
        (205.14, d9, None),
        (27.66, 5.6, 1.5927),  # 10
        (-20.84, 1.76, 1.85),
        (35.87, 19.5, None),
        (-14.67, 9.26, 1.7292),
        (-46.96, 12.8, None),
        (172.0, 11.0, 1.7006),  # 15
        (-185.77, d16, None),
        (0.0, 3.0, 1.5168),
        (0.0, d18, None),  # 18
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
print(json.dumps(out))

"""Zoom lens, 11 elements, 36.19 to 135.05 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20, d22
    1: (26.09, 14.12, 1.0, 6.970821),
    2: (10.08, 3.38, 37.14, 6.875897),
    3: (0.96, 0.51, 75.09, 6.704944),
}


def rows(d4, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-108.75, 1.75, 1.83481),  # 1
        (26.52, 2.5, None),
        (30.55, 4.7, 1.74077),
        (391.32, d4, None),
        (38.53, 3.17, 1.51633),  # 5
        (-85.8, 0.2, None),
        (26.78, 4.73, 1.58267),
        (-31.69, 1.71, 1.84666),
        (126.19, 5.74, None),
        (0.0, 0.8, None),  # 10
        (62.28, 1.08, 1.834),
        (21.92, 1.18, None),
        (39.71, 2.95, 1.68893),
        (-52.35, d14, None),
        (82.28, 3.5, 1.58144),  # 15
        (-35.3, 0.1, None),
        (384.26, 1.3, 1.834),
        (35.12, 5.96, None),
        (-15.29, 1.5, 1.60311),
        (-53.93, d20, None),  # 20
        (-117.0, 2.0, 1.60311),
        (-192.4, d22, None),  # 22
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

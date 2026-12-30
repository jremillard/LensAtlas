"""Zoom lens, 10 elements, 24.9 to 53.8 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d21
    1: (28.84, 1.17, 36.260999),
    2: (21.32, 4.2, 36.252636),
    3: (0.26, 22.49, 36.251863),
}


def rows(d8, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (111.08, 3.24, 1.65844),  # 1
        (5320.68, 0.2, None),
        (132.92, 1.43, 1.8061),
        (18.53, 5.78, None),
        (212.85, 1.28, 1.804),  # 5
        (35.68, 2.16, None),
        (28.29, 3.49, 1.80518),
        (108.31, d8, None),
        (69.68, 2.63, 1.60311),
        (-63.73, 1.46, None),  # 10
        (0.0, 0.5, None),
        (18.7, 3.07, 1.713),
        (66.73, 4.07, None),
        (-51.14, 3.8, 1.84666),
        (20.34, 1.24, None),  # 15
        (2204.17, 1.67, 1.62004),
        (-76.95, 0.2, None),
        (114.31, 2.72, 1.62004),
        (-22.68, d19, None),
        (43.03, 1.5, 1.48749),  # 20
        (33.37, d21, None),  # 21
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

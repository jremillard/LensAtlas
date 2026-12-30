"""Zoom lens, 13 elements, 72 to 204.85 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d16, d21, d25
    1: (6.27, 28.41, 2.94, 18.5, 45.887782),
    2: (38.43, 13.38, 17.97, 11.01, 53.360072),
    3: (54.27, 7.63, 23.72, 2.16, 62.210519),
}


def rows(d5, d9, d16, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (150.746, 2.7, 1.80518),  # 1
        (80.776, 8.0, 1.51633),
        (-181.801, 0.2, None),
        (58.737, 5.0, 1.48749),
        (106.831, d5, None),  # 5
        (-71.701, 2.0, 1.804),
        (29.328, 2.5, None),
        (35.322, 3.8, 1.84666),
        (149.997, d9, None),
        (0.0, 5.0, None),  # 10
        (-35.7, 1.8, 1.834),
        (-595.193, 0.5, None),
        (-318.232, 5.0, 1.48749),
        (-30.632, 0.2, None),
        (171.816, 5.5, 1.51112),  # 15
        (-40.947, d16, None),
        (42.424, 7.3, 1.48749),
        (-42.424, 1.6, 1.834),
        (-252.465, 0.2, None),
        (89.59, 3.0, 1.51633),  # 20
        (-248.663, d21, None),
        (-273.03, 2.5, 1.80518),
        (-52.74, 1.2, None),
        (-51.122, 1.8, 1.7725),
        (39.659, d25, None),  # 25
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

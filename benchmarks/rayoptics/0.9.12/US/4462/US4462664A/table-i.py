"""Zoom lens, 13 elements, 51.5 to 195 mm, f/2.88 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d23
    1: (1.0, 49.31, 10.825, 40.61596),
    2: (15.525, 31.944, 5.46, 49.05026),
    3: (25.714, 15.651, 2.224, 58.63255),
    4: (31.992, 2.0, 0.5, 68.06373),
}


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-331.909, 2.0, 1.847),  # 1
        (77.893, 8.325, 1.531),
        (-105.577, 0.2, None),
        (75.55, 5.264, 1.741),
        (-738.126, d5, None),  # 5
        (-273.757, 4.99, 1.847),
        (-39.174, 2.0, 1.697),
        (74.538, 4.086, None),
        (-53.121, 1.5, 1.697),
        (148.879, d10, None),  # 10
        (46.961, 4.902, 1.608),
        (-929.669, 0.2, None),
        (726.86, 6.485, 1.587),
        (-31.445, 1.5, 1.847),
        (-260.591, d15, None),  # 15
        (23.96, 8.148, 1.517),
        (249.885, 11.397, None),
        (64.858, 1.5, 1.804),
        (16.77, 0.467, None),
        (18.004, 6.44, 1.648),  # 20
        (-46.653, 2.692, None),
        (-18.862, 1.5, 1.834),
        (-106.74, d23, None),  # 23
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

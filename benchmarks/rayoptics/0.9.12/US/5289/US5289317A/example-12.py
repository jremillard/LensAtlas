"""Zoom lens, 11 elements, 36.2 to 101.85 mm, f/2.9 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (18.75, 7.81, 11.416528),
    2: (8.67, 2.25, 33.21672),
    3: (0.3, 0.35, 59.484036),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-72.16, 1.7, 1.6968),  # 1
        (24.97, 2.98, None),
        (29.68, 3.55, 1.68893),
        (138.53, d4, None),
        (44.5, 3.03, 1.51633),  # 5
        (-58.21, 0.2, None),
        (25.72, 2.76, 1.57135),
        (56.85, 1.0, None),
        (58.72, 3.96, 1.58144),
        (-22.55, 1.3, 1.84666),  # 10
        (89.41, 1.74, None),
        (0.0, 4.23, None),
        (32.19, 1.2, 1.834),
        (21.45, 1.29, None),
        (46.5, 3.16, 1.62004),  # 15
        (-36.12, d16, None),
        (410.84, 3.22, 1.64769),
        (-28.01, 3.21, None),
        (-21.7, 1.2, 1.744),
        (67.74, 4.28, None),  # 20
        (-17.96, 1.5, 1.62299),
        (-27.36, d22, None),  # 22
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

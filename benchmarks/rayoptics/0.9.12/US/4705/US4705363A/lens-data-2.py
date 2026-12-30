"""Zoom lens, 16 elements, 36 to 131 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d25, d26, d31
    1: (1.251, 25.8496, 4.1221, 1.3912, 4.2, 45.476028),
    2: (15.693, 11.4076, 4.4405, 0.7147, 19.0, 45.442886),
    3: (22.416, 4.6846, 3.62, 8.2583, 19.0, 45.419865),
    4: (26.151, 0.9496, 1.8277, 13.7856, 19.0, 45.400038),
}


def rows(d5, d13, d14, d25, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (140.85, 2.5, 1.80518),  # 1
        (54.67, 9.3, 1.65844),
        (-2123.39, 0.12, None),
        (56.28, 5.97, 1.6968),
        (270.49, d5, None),  # 5
        (214.21, 1.5, 1.883),
        (21.3, 5.58, None),
        (-59.61, 1.2, 1.883),
        (73.22, 2.32, None),
        (44.56, 4.54, 1.84666),  # 10
        (-41.57, 1.81, None),
        (-32.13, 1.05, 1.834),
        (-177.59, d13, None),
        (0.0, d14, None),
        (130.36, 2.45, 1.65844),  # 15
        (-224.31, 0.12, None),
        (60.43, 2.45, 1.65844),
        (145.24, 0.12, None),
        (39.25, 2.26, 1.72342),
        (89.12, 0.12, None),  # 20
        (25.86, 7.44, 1.51742),
        (-247.59, 5.9, 1.84666),
        (19.58, 4.92, None),
        (143.91, 3.32, 1.67003),
        (-48.33, d25, None),  # 25
        (0.0, d26, None),
        (-52.38, 1.4, 1.7725),
        (486.72, 2.48, 1.51742),
        (-332.31, 2.45, None),
        (128.7, 4.83, 1.62299),  # 30
        (-53.21, d31, None),  # 31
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

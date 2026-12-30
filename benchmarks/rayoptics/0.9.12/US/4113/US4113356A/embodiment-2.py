"""Zoom lens, 19 elements, 16 to 192 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d34
    1: (0.8, 67.52, 1.74, 25.094112),
    2: (44.1, 11.35, 14.63, 25.086492),
    3: (65.9, 2.43, 1.74, 25.085212),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (133.1, 14.0, 1.56873),  # 1
        (933.228, 0.2, None),
        (168.206, 3.0, 1.78472),
        (88.024, 4.0, None),
        (102.995, 12.5, 1.48749),  # 5
        (707.554, 0.2, None),
        (84.944, 12.5, 1.48749),
        (431.464, d8, None),
        (193.259, 8.0, 1.80518),
        (-79.919, 1.8, 1.757),  # 10
        (42.365, 6.4, None),
        (-415.18, 3.2, 1.80518),
        (-60.449, 1.4, 1.757),
        (73.901, 5.2, None),
        (-38.899, 1.4, 1.62299),  # 15
        (194.328, d16, None),
        (-39.838, 0.8, 1.55963),
        (34.34, 2.4, 1.54072),
        (-243.527, d19, None),
        (274.36, 2.5, 1.51633),  # 20
        (-56.628, 0.1, None),
        (93.57, 2.5, 1.51633),
        (-151.963, 0.432, None),
        (156.152, 4.0, 1.51633),
        (-1290.335, 0.2, None),  # 25
        (21.067, 8.5, 1.51633),
        (-31.823, 1.8, 1.744),
        (3069.674, 8.0, None),
        (58.26, 1.8, 1.76182),
        (16.565, 5.0, None),  # 30
        (109.745, 4.5, 1.51633),
        (-61.884, 0.2, None),
        (24.68, 4.5, 1.51633),
        (166.289, d34, None),  # 34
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

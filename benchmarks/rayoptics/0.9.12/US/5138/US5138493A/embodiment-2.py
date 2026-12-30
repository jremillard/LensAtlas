"""Projection lens, 13 elements, 85.1 to 102 mm, f/12 to 9.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d6, d13, d22, d24
    1: (1.07, 4.73, 5.3, 19.14, 7.1995e-06),
    2: (8.42, 3.25, 7.13, 11.43, -5.1298e-06),
    3: (14.35, 1.95, 8.79, 5.14, 3.606e-07),
}


def rows(d1, d6, d13, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (17.49, 4.09, 1.5176),
        (-66.09, 1.0, 1.85),
        (61.19, 0.15, None),
        (28.9, 1.96, 1.6405),  # 5
        (81.34, d6, None),
        (30.0, 4.22, 1.5407),
        (-30.0, 1.0, 1.85),
        (16.25, 1.54, None),
        (18.8, 3.64, 1.4875),  # 10
        (103.44, 0.82, None),
        (72.41, 3.18, 1.62),
        (-32.4, d13, None),
        (-18.17, 4.44, 1.62),
        (-10.79, 1.0, 1.85),  # 15
        (-260.56, 7.1, None),
        (60.84, 5.29, 1.8052),
        (-60.84, 2.71, None),
        (-26.57, 1.5, 1.85),
        (-255.26, 7.53, None),  # 20
        (-21.24, 5.6, 1.5182),
        (-19.86, d22, None),
        (0.0, 3.0, 1.5168),
        (0.0, d24, None),  # 24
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

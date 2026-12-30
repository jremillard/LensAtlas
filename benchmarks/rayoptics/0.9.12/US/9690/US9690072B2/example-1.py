"""Camera lens, 9 elements, 25 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14
    1: (1e10, 2.5),
    2: (247.7, 5.36268),
    3: (122.98, 8.22537),
}


def rows(d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (124.713, 1.4, 1.62004),  # 1
        (18.531, 5.11, None),
        (27.57, 4.43, 1.83481),
        (-49.616, 0.2, None),
        (18.49, 4.08, 1.83481),  # 5
        (28.936, 1.98, None),
        (-150.973, 1.25, 1.62004),
        (13.827, 4.0, None),
        (0.0, 2.66, None),
        (-31.113, 4.24, 1.80518),  # 10
        (25.503, 6.93, 1.804),
        (-25.503, 0.2, None),
        (37.602, 3.34, 1.804),
        (-129.435, d14, None),
        (70.773, 1.25, 1.64769),  # 15
        (18.143, 0.6, None),
        (22.865, 3.37, 1.804),
        (156.172, 12.57, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.0, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

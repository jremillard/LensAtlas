"""Telephoto lens, 7 elements, 75 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7
    1: (1e10, 5.5396),
    2: (549.88, 10.56583),
    3: (299.83, 15.59206),
}


def rows(d7):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (37.839, 3.82, 1.618),  # 1
        (272.474, 11.49, None),
        (27.476, 5.44, 1.497),
        (-70.667, 3.09, 1.60342),
        (18.755, 0.88, None),  # 5
        (26.305, 3.06, 1.788),
        (77.619, d7, None),
        (0.0, 2.0, None),
        (-56.871, 6.95, 1.84666),
        (-18.512, 2.13, 1.62004),  # 10
        (17.14, 10.5, None),
        (26.847, 3.41, 1.6779),
        (-414.636, 20.19, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.0, None),  # 15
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

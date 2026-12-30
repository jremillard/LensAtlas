"""Magnifying endoscope objective, 10 elements, 1.787 to 2.336 mm, f/5.87 to 7.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.089  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (20.0, 0.15, 2.57),
    2: (2.0, 1.47, 1.26),
    3: (0.88, 2.53, 0.2),
}


def rows(d10, d14):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.36, 1.883),  # 1
        (1.318, 0.73, None),
        (0.0, 0.62, 1.514),
        (0.0, 0.47, None),
        (7.097, 1.69, 1.48749),  # 5
        (-1.911, 0.24, 1.84666),
        (-2.14, 0.02, None),
        (4.116, 0.82, 1.64),
        (-2.181, 0.12, 2.0033),
        (-5.343, d10, None),  # 10
        (0.0, 0.02, None),
        (-5.181, 0.19, 1.603),
        (1.143, 0.24, 1.68893),
        (2.182, d14, None),
        (6.99, 1.0, 1.48749),  # 15
        (-3.748, 0.12, None),
        (3.54, 1.16, 1.497),
        (-5.952, 0.22, None),
        (-4.732, 0.42, 1.92286),
        (-90.467, 1.55, None),  # 20
        (0.0, 0.4, 1.52287),
        (0.0, 1.35, None),
        (0.0, 1.2, 1.51633),
        (0.0, 0.0, None),  # 24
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
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

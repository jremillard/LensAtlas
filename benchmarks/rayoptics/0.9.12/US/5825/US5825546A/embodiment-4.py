"""Telephoto lens, 14 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14, d23
    1: (1e10, 6.0881, 4.9909, 41.2953, 57.701977),
    2: (432.1614, 13.1805, 16.8115, 29.4747, 57.70207),
    3: (244.7331, 6.6987, 34.9074, 10.7682, 57.702023),
}


def rows(d5, d8, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (183.015, 2.3, 1.80384),  # 1
        (80.2, 6.4, 1.49782),
        (-210.359, 0.3, None),
        (68.3, 5.5, 1.49782),
        (696.519, d5, None),  # 5
        (73.297, 2.3, 1.79631),
        (36.623, 8.1, 1.60311),
        (487.935, d8, None),
        (204.17, 1.8, 1.61272),
        (28.834, 4.6, 1.80384),  # 10
        (56.72, 3.4, None),
        (-99.8, 3.7, 1.80518),
        (-56.846, 1.8, 1.62041),
        (46.587, d14, None),
        (-2925.357, 1.8, 1.72825),  # 15
        (77.0, 5.5, 1.6228),
        (-55.283, 27.8, None),
        (-141.646, 4.0, 1.78472),
        (-96.153, 12.1, None),
        (-63.926, 2.5, 1.80454),  # 20
        (267.372, 0.85, None),
        (109.199, 5.0, 1.76684),
        (-165.108, d23, None),  # 23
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

"""Telephoto lens, 14 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14, d23
    1: (1e10, 5.8414, 4.7927, 41.4987, 46.314981),
    2: (432.4466, 12.9846, 16.6981, 29.5933, 46.315997),
    3: (244.6013, 5.8383, 34.9466, 11.3448, 46.317701),
}


def rows(d5, d8, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (181.243, 2.3, 1.80384),  # 1
        (80.554, 6.4, 1.49782),
        (-184.652, 0.3, None),
        (66.099, 5.5, 1.49782),
        (328.393, d5, None),  # 5
        (73.287, 2.3, 1.79631),
        (36.623, 8.1, 1.60311),
        (565.583, d8, None),
        (165.231, 1.8, 1.6228),
        (28.834, 4.6, 1.80384),  # 10
        (57.0, 3.45, None),
        (-97.406, 3.7, 1.80518),
        (-56.037, 1.8, 1.62041),
        (45.132, d14, None),
        (681.031, 1.8, 1.72825),  # 15
        (74.0, 4.7, 1.62041),
        (-54.67, 43.04, None),
        (-63.9, 2.3, 1.74443),
        (2095.159, 0.3, None),
        (86.0, 6.5, 1.54814),  # 20
        (-49.964, 2.0, None),
        (-50.049, 2.3, 1.744),
        (-128.959, d23, None),  # 23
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

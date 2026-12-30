"""Telephoto lens, 15 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14, d25
    1: (1e10, 5.9088, 4.809, 40.7581, 52.873795),
    2: (432.3816, 13.052, 16.7144, 28.8528, 52.874345),
    3: (244.5363, 5.9058, 34.9629, 10.6043, 52.875456),
}


def rows(d5, d8, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (181.243, 2.3, 1.80384),  # 1
        (79.786, 6.4, 1.49782),
        (-188.306, 0.3, None),
        (66.3, 5.5, 1.49782),
        (355.501, d5, None),  # 5
        (73.263, 2.3, 1.79631),
        (36.623, 8.1, 1.60311),
        (563.591, d8, None),
        (167.211, 1.8, 1.6228),
        (28.834, 4.6, 1.80384),  # 10
        (57.082, 3.45, None),
        (-97.0, 3.7, 1.80518),
        (-55.097, 1.8, 1.62041),
        (45.166, d14, None),
        (679.626, 1.8, 1.72825),  # 15
        (77.188, 5.5, 1.62041),
        (-53.426, 31.1, None),
        (-70.446, 2.3, 1.74443),
        (-276.727, 2.3, None),
        (69.15, 2.5, 1.552),  # 20
        (50.947, 5.8, None),
        (58.323, 6.0, 1.552),
        (-102.0, 1.5, None),
        (-100.0, 2.0, 1.552),
        (264.33, d25, None),  # 25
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

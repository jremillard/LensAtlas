"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.136 mm, f/9.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.057  # no value depends on it

POSITIONS = {  # object distance, d7, d9, d10, d13
    1: (18.95, 1.05, 0.17, 0.17, 1.37),
    2: (1.93, 0.15, 1.07, 0.92, 0.62),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.35, 1.88299),  # 1
        (1.4691, 0.59, None),
        (0.0, 0.3, 2.001),
        (0.0, 0.66, None),
        (-3.6492, 0.39, 1.88299),  # 5
        (1.2133, 1.07, 1.497),
        (-1.5391, d7, None),
        (3.1244, 0.69, 1.497),
        (-2.1743, d9, None),
        (0.0, d10, None),  # 10
        (0.0, 0.64, 1.92286),
        (-1.3023, 0.25, 1.95375),
        (2.2754, d13, None),
        (2.7824, 1.23, 1.43875),
        (-3.5051, 0.1, None),  # 15
        (2.9348, 1.31, 1.43875),
        (-1.9932, 0.35, 1.92286),
        (-6.1308, 1.2426, None),
        (0.0, 3.2, 1.88299),
        (0.0, 0.4, 1.47144),  # 20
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

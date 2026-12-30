"""Zoom projection lens for microfilm, 20.7 to 42.2 mm, 23 to 48 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 993.3  # of the object

POSITIONS = {  # d6, d9, d20, d24
    1: (1.0, 0.4, 11.36, 8.71),
    2: (8.8, 3.25, 5.94, 3.51),
    3: (12.77, 2.92, 0.59, 5.22),
}


def rows(d6, d9, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.86, 1.8467),  # 1
        (-14.08, 1.0, 1.6057),
        (32.6, 2.17, None),
        (-13.92, 1.0, 1.85),
        (-24.92, 0.5, None),  # 5
        (0.0, d6, None),
        (63.53, 5.96, 1.618),
        (-11.84, 1.2, 1.8467),
        (-52.48, d9, None),
        (26.74, 4.67, 1.8074),  # 10
        (-51.73, 0.15, None),
        (14.52, 8.65, 1.4875),
        (-17.49, 1.3, 1.8467),
        (-32.47, 0.15, None),
        (-94.29, 1.5, 1.85),  # 15
        (8.8, 1.05, None),
        (18.03, 2.88, 1.8467),
        (-26.14, 0.79, None),
        (-12.8, 1.0, 1.8074),
        (65.05, d20, None),  # 20
        (79.72, 4.42, 1.744),
        (-19.8, 0.15, None),
        (-39.5, 1.5, 1.85),
        (0.0, d24, None),
        (0.0, 3.0, 1.5168),  # 25
        (0.0, 0.0, None),  # 26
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))

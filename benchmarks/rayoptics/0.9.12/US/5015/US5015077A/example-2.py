"""Zoom projection lens for microfilm, 19.8 to 42.3 mm, 23 to 50 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.99  # no value depends on it
DISTANCE = 990.8  # of the object

POSITIONS = {  # d6, d9, d20, d24
    1: (2.0, 0.4, 12.56, 7.4),
    2: (8.74, 4.47, 5.69, 3.51),
    3: (13.38, 3.82, 0.57, 4.63),
}


def rows(d6, d9, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.86, 1.8074),  # 1
        (-13.77, 1.0, 1.4875),
        (24.55, 2.24, None),
        (-12.06, 1.0, 1.85),
        (-24.49, 0.5, None),  # 5
        (0.0, d6, None),
        (95.45, 5.83, 1.618),
        (-12.17, 1.2, 1.8467),
        (-31.85, d9, None),
        (22.79, 5.07, 1.7569),  # 10
        (-128.25, 0.15, None),
        (20.34, 10.15, 1.4875),
        (-15.04, 1.3, 1.8467),
        (-23.9, 0.15, None),
        (-60.81, 1.2, 1.8467),  # 15
        (11.0, 0.81, None),
        (18.72, 4.41, 1.8467),
        (-25.5, 1.03, None),
        (-11.69, 1.0, 1.85),
        (154.75, d20, None),  # 20
        (192.47, 3.56, 1.8467),
        (-27.0, 0.15, None),
        (-85.07, 1.0, 1.85),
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

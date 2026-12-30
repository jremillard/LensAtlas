"""Zoom lens, 8 elements, 112.67 to 117 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14
    1: (1e10, 5.29, 18.3, 81.57743),
    2: (5946.88, 6.31, 17.28, 81.57742),
    3: (856.22, 12.99, 10.6, 81.57733),
}


def rows(d6, d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (132.332, 5.75, 1.72916),  # 1
        (-240.546, 1.01, None),
        (45.7, 9.2, 1.497),
        (-177.826, 0.23, None),
        (-159.988, 2.76, 1.64769),  # 5
        (108.068, d6, None),
        (-144.27, 4.0, 1.84666),
        (-62.674, 4.0, 1.54814),
        (38.175, d9, None),
        (-39.721, 1.5, 1.6727),  # 10
        (303.045, 5.91, 1.804),
        (-50.157, 0.2, None),
        (-366.502, 4.24, 1.804),
        (-72.903, d14, None),  # 14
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

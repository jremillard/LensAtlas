"""Magnifying endoscope objective, 9 elements, 1.758 to 2.024 mm, f/7 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.088  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (16.0, 0.16, 2.56),
    2: (3.38, 1.06, 1.66),
    3: (2.0, 1.72, 1.0),
}


def rows(d9, d13):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.36, 1.883),  # 1
        (1.297, 0.73, None),
        (0.0, 0.62, 1.514),
        (0.0, 1.13, None),
        (-8.3111, 0.88, 1.48749),  # 5
        (-1.98, 0.01, None),
        (3.24, 1.2, 1.51633),
        (-2.332, 0.24, 2.0033),
        (-4.319, d9, None),
        (0.0, 0.02, None),  # 10
        (0.0, 0.28, 1.48749),
        (1.257, 0.52, 1.5927),
        (1.927, d13, None),
        (4.593, 1.08, 1.48749),
        (-5.372, 0.02, None),  # 15
        (3.767, 1.19, 1.51633),
        (-4.774, 0.42, 1.92286),
        (52.579, 0.29, None),
        (0.0, 0.4, 1.52287),
        (0.0, 0.56, None),  # 20
        (0.0, 2.75, 1.51633),
        (0.0, 0.0, None),  # 22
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

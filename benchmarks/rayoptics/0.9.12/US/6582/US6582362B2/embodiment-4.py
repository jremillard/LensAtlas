"""Endoscope objective, 6 elements, 0.97 to 1.01 mm, f/9.55 to 11.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d9, d14
    1: (0.11, -0.01869482),
    2: (0.91, -0.01295125),
}


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.1534, 1.57135),  # 1
        (0.3578, 0.1678, None),
        (1.8555, 0.4111, 1.80518),
        (0.0, 0.0163, None),
        (0.0, 0.5018, 1.48749),  # 5
        (-0.5889, 0.1217, None),
        (0.0, 0.5332, 1.53996),
        (-0.5918, 0.1775, 1.80518),
        (-1.1384, d9, None),
        (10.0, 0.4558, 1.51633),  # 10
        (0.0, 0.0212, None),
        (0.0, 0.9357, 1.51633),
        (0.0, 1.0322, 1.51633),
        (0.0, d14, None),  # 14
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

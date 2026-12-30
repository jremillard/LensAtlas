"""Telecentric projection lens for liquid crystal panels, f = 100.3 mm, F/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (36.579, 46.249),
    2: (38.619, 50.173),
    3: (43.347, 59.266),
}


def rows(d13, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (63.727, 6.0, 1.48749),  # 1
        (30.261, 19.962, None),
        (1306.9, 6.0, 1.48749),
        (53.512, 4.168, None),
        (268.04, 4.782, 1.80518),  # 5
        (-140.67, 21.328, None),
        (-9366.4, 9.613, 1.67003),
        (-46.582, 0.795, None),
        (-60.534, 2.75, 1.68893),
        (79.523, 11.38, 1.62041),  # 10
        (-67.404, 0.5, None),
        (52.593, 10.0, 1.80518),
        (47.367, d13, None),
        (-494.1, 4.0, 1.80514),
        (95.26, 6.618, None),  # 15
        (-341.97, 5.802, 1.62041),
        (-93.753, d17, None),
        (171.38, 16.294, 1.72342),
        (-211.78, 9.25, None),
        (0.0, 63.715, 1.51633),  # 20
        (0.0, 6.539797, None),  # 21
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

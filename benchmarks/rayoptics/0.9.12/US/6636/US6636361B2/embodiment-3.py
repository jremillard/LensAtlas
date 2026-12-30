"""Zoom projection lens, 12 elements, 36.8 to 47.4 mm, f/2.34 to 2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d30
    1: (8.71, 0.9, 9.35, 0.6, 0.840302),
    2: (1.22, 7.13, 6.97, 4.24, 0.831491),
}


def rows(d6, d13, d15, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (150.04, 2.36, 1.834),  # 1
        (-696.122, 0.15, None),
        (82.762, 1.5, 1.487),
        (20.236, 8.31, None),
        (-38.521, 1.3, 1.581),  # 5
        (-616.553, d6, None),
        (60.301, 3.59, 1.834),
        (-86.15, 3.5, None),
        (45.137, 5.25, 1.596),
        (-28.384, 1.1, 1.84),  # 10
        (-99.31, 9.19, None),
        (-59.23, 1.61, 1.773),
        (-32.257, d13, None),
        (-332.636, 0.85, 1.487),
        (27.666, d15, None),  # 15
        (-15.568, 1.54, 1.728),
        (52.406, 8.34, 1.487),
        (-24.55, 0.15, None),
        (-168.986, 4.63, 1.72),
        (-37.428, d20, None),  # 20
        (72.965, 7.06, 1.72),
        (-77.213, 12.0, None),
        (0.0, 32.0, 1.516),
        (0.0, 0.0, None),
        (0.0, 0.8, 1.52),  # 25
        (0.0, 0.0, None),
        (0.0, 1.7, 1.52),
        (0.0, 0.0, None),
        (0.0, 0.5, 1.52),
        (0.0, d30, None),  # 30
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

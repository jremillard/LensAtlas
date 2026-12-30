"""Zoom lens, 13 elements, 39 to 90.003 mm, f/4.04 to 7.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d19, d25
    1: (2.9999, 4.477, 13.5729, 6.885295),
    2: (8.8761, 4.6135, 7.5602, 21.576072),
    3: (16.5386, 1.498, 3.0131, 40.733691),
}


def rows(d6, d12, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-283.994, 1.5, 1.84042),  # 1
        (28.414, 1.4, None),
        (31.513, 5.8, 1.49782),
        (-123.349, 0.1, None),
        (33.106, 5.5, 1.59319),  # 5
        (-84.046, d6, None),
        (-31.488, 1.2, 1.80411),
        (17.072, 3.0, 1.74077),
        (-62.389, 1.4, None),
        (-64.722, 1.5, 1.49782),  # 10
        (-23.955, 2.0, None),
        (0.0, d12, None),
        (-13.794, 5.7, 1.49782),
        (-9.913, 1.4, 1.84666),
        (-16.252, 0.1, None),  # 15
        (-46.718, 2.0, 1.48749),
        (-17.605, 0.1, None),
        (58.479, 1.7, 1.48749),
        (-51.884, d19, None),
        (-27.261, 3.0, 1.80518),  # 20
        (-20.085, 4.2, None),
        (-19.025, 1.3, 1.64),
        (-517.081, 6.0, None),
        (-18.714, 1.4, 1.64),
        (-43.972, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

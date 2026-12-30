"""Zoom lens, 11 elements, 9.27024 to 26.18923 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d12, d14, d30
    1: (1.0, 1.5, 13.563, 0.1250346),
    2: (7.934, 2.9, 5.229, 0.1250248),
    3: (13.263, 1.5, 1.3, 0.1251007),
}


def rows(d6, d12, d14, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (52.7724, 1.6, 1.80518),  # 1
        (30.0613, 0.77, None),
        (43.9272, 3.13, 1.60311),
        (-333.8261, 0.15, None),
        (20.038, 3.93, 1.60311),  # 5
        (118.3378, d6, None),
        (78.8559, 0.9, 1.8061),
        (8.5856, 2.24, None),
        (-14.7838, 0.9, 1.60311),
        (14.7838, 0.9, None),  # 10
        (16.4818, 1.95, 1.80518),
        (69.15, d12, None),
        (60.14, 1.6, 1.80518),
        (-76.2375, d14, None),
        (0.0, 1.6, None),  # 15
        (14.7665, 2.8, 1.66998),
        (-24.7859, 0.24, None),
        (-15.4459, 6.0, 1.80518),
        (18.534, 0.48, None),
        (57.7994, 3.0, 1.60311),  # 20
        (-15.8058, 0.15, None),
        (23.1503, 2.8, 1.60311),
        (-33.8397, 13.1, None),
        (0.0, 1.0, 1.51633),
        (0.0, 4.8, 1.54771),  # 25
        (0.0, 1.0, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

"""Zoom lens, 10 elements, 83.2 to 192.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d13, d17
    1: (1.99, 25.94, 0.57, 20.1, 40.157643),
    2: (26.99, 16.9, 9.6, 11.07, 49.213996),
    3: (40.32, 6.84, 19.67, 1.0, 59.390691),
}


def rows(d4, d7, d10, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (53.19, 1.8, 1.80518),  # 1
        (38.99, 0.43, None),
        (43.24, 5.3, 1.60311),
        (-336.73, d4, None),
        (-47.51, 1.1, 1.8061),  # 5
        (28.75, 3.0, 1.80518),
        (1309.64, d7, None),
        (-116.99, 1.1, 1.84666),
        (91.0, 4.5, 1.60311),
        (-29.97, d10, None),  # 10
        (31.19, 5.8, 1.53172),
        (-32.04, 1.0, 1.834),
        (-105.71, d13, None),
        (-121.38, 2.8, 1.80518),
        (-28.71, 1.1, None),  # 15
        (-26.73, 1.2, 1.7725),
        (40.08, d17, None),  # 17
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

"""Zoom lens, 9 elements, 100 to 188.9 mm, f/3.6 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (48.87, 36.71, 23.52747),
    2: (26.65, 21.12, 61.321223),
    3: (2.21, 19.15, 87.724665),
}


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (564.61, 4.72, 1.744),  # 1
        (53.18, 6.22, None),
        (56.79, 11.82, 1.72825),
        (111.01, d4, None),
        (61.69, 11.74, 1.60311),  # 5
        (-670.44, 0.42, None),
        (43.08, 9.96, 1.51633),
        (272.08, 2.51, None),
        (-172.38, 11.51, 1.80518),
        (42.99, 3.14, None),  # 10
        (125.38, 7.7, 1.72825),
        (-89.25, d12, None),
        (-89.16, 12.35, 1.5927),
        (-53.44, 6.75, None),
        (-49.55, 3.61, 1.60311),  # 15
        (-84.89, 6.46, None),
        (-49.4, 4.17, 1.60311),
        (-98.91, d18, None),  # 18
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

"""Zoom lens, 12 elements, 9.201 to 43.729 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d22
    1: (1.3779, 22.6494, 16.6646, 9.371288),
    2: (15.5379, 16.154, 9.0, 9.371288),
    3: (22.0333, 1.994, 16.6646, 9.371308),
}


def rows(d5, d10, d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (96.11, 1.4, 1.80518),  # 1
        (39.46, 7.3, 1.58913),
        (-112.5, 0.1, None),
        (30.84, 4.5, 1.58913),
        (109.18112, d5, None),  # 5
        (304.2, 0.9, 1.62299),
        (13.14, 2.7, None),
        (-18.72, 0.9, 1.6935),
        (14.88, 2.5, 1.80518),
        (195.66025, d10, None),  # 10
        (74.09, 1.7, 1.58913),
        (-39.75386, d12, None),
        (13.2, 3.3, 1.6935),
        (88.5, 1.5, None),
        (-20.0, 4.9, 1.80518),  # 15
        (33.0, 3.7, None),
        (480.0, 3.2, 1.6935),
        (-19.1, 0.1, None),
        (18.4, 3.2, 1.6935),
        (-38.6, 3.3, None),  # 20
        (-13.9, 0.8, 1.78472),
        (-33.89101, d22, None),  # 22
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

"""Zoom lens, 10 elements, 6.15 to 17.5 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d20, d22
    1: (3.6, 19.58, 1.5, 0.011179),
    2: (10.34, 8.05, 6.29, 0.009775),
    3: (9.99, 3.0, 11.71, -0.01798),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (53.595, 1.4, 1.80518),  # 1
        (36.114, 0.0, None),
        (36.114, 2.85, 1.6968),
        (-346.993, d4, None),
        (18.487, 1.0, 1.7725),  # 5
        (5.744, 3.46, None),
        (-14.666, 1.0, 1.7725),
        (31.999, 0.1, None),
        (14.503, 2.3, 1.84666),
        (-319.236, d10, None),  # 10
        (-309.023, 1.92, 1.6968),
        (-19.418, 0.1, None),
        (14.518, 3.1, 1.7725),
        (-106.483, 0.36, None),
        (-26.562, 1.0, 1.84666),  # 15
        (26.562, 2.16, None),
        (17.284, 3.5, 1.80518),
        (10.313, 0.46, None),
        (18.044, 2.4, 1.7725),
        (-18.044, d20, None),  # 20
        (0.0, 17.0, 1.49782),
        (0.0, d22, None),  # 22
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

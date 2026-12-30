"""Zoom lens, 15 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d25
    1: (5.5063, 38.4072, 10.0201, 80.035833),
    2: (47.4063, 20.8317, 6.6455, 80.031152),
    3: (61.2863, 3.3863, 17.1509, 80.021823),
}


def rows(d6, d11, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (138.367, 2.95, 1.76182),  # 1
        (89.272, 0.04, None),
        (87.827, 7.86, 1.43387),
        (-377.237, 0.2, None),
        (105.007, 4.92, 1.48749),  # 5
        (1667.581, d6, None),
        (-300.275, 1.42, 1.6968),
        (53.985, 4.49, None),
        (-53.581, 1.42, 1.6968),
        (53.649, 3.41, 1.84666),  # 10
        (-31457.102, d11, None),
        (102.463, 5.36, 1.51742),
        (-32.436, 2.26, 1.80518),
        (-58.526, d14, None),
        (23.486, 7.86, 1.55963),  # 15
        (-271.472, 1.97, 1.7725),
        (91.173, 1.18, None),
        (35.431, 2.46, 1.834),
        (14.363, 6.68, 1.60729),
        (43.732, 7.85, None),  # 20
        (260.534, 2.69, 1.57501),
        (-42.597, 2.93, None),
        (-21.314, 1.62, 1.816),
        (28.523, 4.85, 1.5927),
        (-48.082, d25, None),  # 25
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

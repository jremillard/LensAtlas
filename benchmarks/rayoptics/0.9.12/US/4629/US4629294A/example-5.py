"""Zoom lens, 14 elements, 36 to 133.4 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26
    1: (1.612, 25.569, 8.0, 41.722731),
    2: (18.432, 10.569, 3.8, 63.956754),
    3: (27.964, 2.069, 1.42, 71.801086),
}


def rows(d5, d12, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (192.581, 2.5, 1.80518),  # 1
        (71.822, 6.18, 1.58913),
        (-174.311, 0.1, None),
        (42.926, 3.86, 1.62299),
        (111.308, d5, None),  # 5
        (137.016, 1.4, 1.883),
        (16.787, 5.68, None),
        (-31.858, 1.53, 1.7859),
        (251.319, 0.1, None),
        (38.134, 7.06, 1.72825),  # 10
        (-14.903, 1.3, 1.834),
        (-71.956, d12, None),
        (0.0, 1.0, None),
        (138.79, 3.37, 1.6968),
        (-114.582, 0.1, None),  # 15
        (53.085, 3.17, 1.6968),
        (150.399, 0.1, None),
        (27.121, 8.7, 1.6968),
        (-27.666, 6.09, 1.85026),
        (22.938, 3.48, None),  # 20
        (-587.464, 3.24, 1.72342),
        (-34.51, d22, None),
        (87.735, 3.55, 1.54072),
        (-23.498, 1.69, None),
        (-23.707, 1.4, 1.83481),  # 25
        (-449.648, d26, None),  # 26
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

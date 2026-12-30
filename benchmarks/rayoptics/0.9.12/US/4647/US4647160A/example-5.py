"""Zoom lens, 10 elements, 100 to 183 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d20
    1: (74.17, 3.79, 135.166456),
    2: (31.16, 31.77, 135.384656),
    3: (3.24, 65.02, 135.718392),
}


def rows(d8, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (527.97, 10.61, 1.60311),  # 1
        (-835.09, 0.69, None),
        (834.67, 4.98, 1.8061),
        (62.46, 17.27, None),
        (664.3, 4.39, 1.804),  # 5
        (117.47, 6.79, None),
        (94.41, 12.65, 1.80518),
        (557.13, d8, None),
        (233.32, 8.37, 1.6228),
        (-266.37, 7.94, None),  # 10
        (68.97, 10.57, 1.713),
        (265.65, 0.52, None),
        (134.55, 9.15, 1.56732),
        (268.61, 4.89, None),
        (-172.48, 13.01, 1.84666),  # 15
        (65.89, 6.7, None),
        (382.0, 10.99, 1.62004),
        (-68.01, d18, None),
        (137.93, 5.17, 1.48749),
        (113.6, d20, None),  # 20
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

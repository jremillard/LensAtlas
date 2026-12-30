"""Zoom lens, 15 elements, 36 to 130 mm, f/3.5 to 4.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (1.5, 19.71, 8.99, 46.44537),
    2: (17.51, 7.18, 2.79, 65.026048),
    3: (23.8, 0.8, 1.65, 72.494403),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (139.922, 2.3, 1.80518),  # 1
        (45.37, 7.1, 1.54771),
        (-519.023, 0.1, None),
        (46.231, 4.7, 1.788),
        (310.015, d5, None),  # 5
        (-900.82, 1.1, 1.72916),
        (17.642, 4.83, None),
        (-244.775, 1.1, 1.7725),
        (28.059, 3.26, 1.80518),
        (453.841, 1.53, None),  # 10
        (-44.106, 1.0, 1.72916),
        (221.444, 0.1, None),
        (36.576, 1.89, 1.84666),
        (69.426, d14, None),
        (37.302, 4.3, 1.55963),  # 15
        (-45.003, 0.1, None),
        (41.356, 3.01, 1.53172),
        (-212.454, 2.31, None),
        (-37.076, 1.39, 1.80518),
        (778.464, d20, None),  # 20
        (39.78, 8.21, 1.55963),
        (-36.597, 5.06, None),
        (-24.314, 1.0, 1.8044),
        (41.654, 2.4, None),
        (-114.304, 3.46, 1.57501),  # 25
        (-28.059, 0.1, None),
        (63.478, 3.68, 1.51633),
        (-69.694, d28, None),  # 28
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

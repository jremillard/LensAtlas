"""Inspection zoom system, second example, 16 to 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 5000.0  # of the object

POSITIONS = {  # d3, d4, d9, d17, d20
    1: (4.31, 7.4, 80.43, 3.36, 48.14),
    2: (4.31, 85.83, 2.0, 47.89, 3.61),
}


def rows(d3, d4, d9, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (105.075, 8.5, 1.5302),  # 1
        (-67.802, 3.5, 1.6588),
        (-190.197, d3, None),
        (0.0, d4, None),
        (116.315, 2.5, 1.4398),  # 5
        (27.98, 3.32, None),
        (-35.992, 2.0, 1.694),
        (18.836, 3.8, 1.7254),
        (273.846, d9, None),
        (29.853, 4.9, 1.4879),  # 10
        (-393.855, 0.1, None),
        (87.218, 2.5, 1.8881),
        (20.982, 4.8, 1.4879),
        (-183.042, 0.1, None),
        (67.313, 2.5, 1.8881),  # 15
        (1451.71, 1.0, None),
        (0.0, d17, None),
        (-45.316, 3.8, 1.7254),
        (-13.143, 2.0, 1.6808),
        (50.479, d20, None),  # 20
        (133.354, 2.5, 1.7434),
        (79.34, 3.2, 1.4398),
        (-114.586, 75.0, None),
        (172.777, 7.9, 1.4879),
        (-43.089, 3.5, 1.5259),  # 25
        (-143.283, 176.39, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

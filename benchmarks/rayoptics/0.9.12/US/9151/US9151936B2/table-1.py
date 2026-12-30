"""Inspection zoom system, first example, 16 to 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 5000.0  # of the object

POSITIONS = {  # d5, d6, d11, d17, d20
    1: (7.17, 0.0, 57.0, 3.0, 64.0),
    2: (7.17, 55.2, 1.8, 61.73, 5.27),
}


def rows(d5, d6, d11, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (57.576, 2.0, 1.7254),  # 1
        (37.013, 7.0, 1.5302),
        (2214.3, 0.1, None),
        (74.931, 6.5, 1.7545),
        (76.45, d5, None),  # 5
        (0.0, d6, None),
        (-193.73, 2.2, 1.4879),
        (24.019, 5.23, None),
        (-77.997, 1.8, 1.6203),
        (17.841, 4.5, 1.7254),  # 10
        (65.137, d11, None),
        (39.228, 1.8, 1.8063),
        (25.976, 7.0, 1.4398),
        (-58.156, 0.1, None),
        (64.554, 3.0, 1.4398),  # 15
        (-172.37, 0.3, None),
        (0.0, d17, None),
        (-33.59, 3.2, 1.7254),
        (-14.935, 1.5, 1.6203),
        (74.944, d20, None),  # 20
        (555.55, 3.0, 1.4398),
        (-32.737, 2.0, 1.7584),
        (-53.246, 71.5, None),
        (35.563, 10.28, 1.6229),
        (-131.46, 7.26, 1.8083),  # 25
        (34.476, 9.2, None),
        (88.532, 8.15, 1.6229),
        (-199.53, 150.0, None),  # 28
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

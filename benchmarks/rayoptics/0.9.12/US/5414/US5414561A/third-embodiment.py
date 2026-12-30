"""Telecentric lens for magnifications 0.8 to 1.25, third embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 146.42  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (68.594, 5.937, 113.029, 146.42),
    2: (93.28, 1.0, 93.28, 146.42),
    3: (113.029, 5.937, 68.594, 146.42),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (122.11, 3.2, 1.75692),  # 1
        (32.75, 8.0, 1.6935),
        (-117.5, d3, None),
        (-73.05, 1.6, 1.52944),
        (33.4, 3.5, 1.60717),  # 5
        (0.0, d6, None),
        (0.0, 3.5, 1.60717),
        (-33.4, 1.6, 1.52944),
        (73.05, d9, None),
        (117.5, 8.0, 1.6935),  # 10
        (-32.75, 3.2, 1.75692),
        (-122.11, d12, None),  # 12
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
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

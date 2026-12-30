"""Relay of a projector with a curved mirror, 1:1, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 0.76  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.489144),  # 1
    (0.0, 29.64, None),
    (0.0, 19.0, 1.489144),
    (-111.67618, 3.53, None),
    (237.40174, 22.53, 1.489144),  # 5
    (-131.61016, 25.35, None),
    (124.28582, 20.0, 1.624081),
    (96.40134, 41.66, None),
    (-161.74108, -41.66, "mirror"),
    (96.40134, -20.0, 1.624081),  # 10
    (124.28582, -25.35, None),
    (-131.61016, -22.53, 1.489144),
    (237.40174, -3.53, None),
    (-111.67618, -19.0, 1.489144),
    (0.0, -29.64, None),  # 15
    (0.0, -3.0, 1.489144),
    (0.0, -0.76, None),  # 17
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))

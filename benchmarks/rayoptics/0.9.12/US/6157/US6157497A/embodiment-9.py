"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 2.23  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-359.7, 0.54, 1.48088),  # 1
    (-2.41, 0.33, 1.60384),
    (-4.79, 0.04, None),
    (7.53, 0.61, 1.48088),
    (-18.03, 1.38, None),  # 5
    (5.71, 0.85, 1.48088),
    (18.35, 0.11, None),
    (7.39, 0.84, 1.60384),
    (3.9, 2.23, None),
    (-9.01, -2.23, "mirror"),  # 10
    (3.9, -0.84, 1.60384),
    (7.39, -0.11, None),
    (18.35, -0.85, 1.48088),
    (5.71, -1.38, None),
    (-18.03, -0.61, 1.48088),  # 15
    (7.53, -0.04, None),
    (-4.79, -0.33, 1.60384),
    (-2.41, -0.54, 1.48088),
    (-359.7, -2.233517, None),  # 19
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

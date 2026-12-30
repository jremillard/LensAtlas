"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 2.33  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-11.87, 0.38, 1.60384),  # 1
    (-5.42, 0.05, None),
    (-85.84, 0.55, 1.50332),
    (-3.0, 0.08, None),
    (-2.94, 0.33, 1.60384),  # 5
    (-18.79, 0.05, None),
    (6.8, 0.44, 1.50332),
    (-10.44, 3.77, None),
    (7.63, 0.33, 1.5267),
    (5.47, 1.35, None),  # 10
    (-9.94, -1.35, "mirror"),
    (5.47, -0.33, 1.5267),
    (7.63, -3.77, None),
    (-10.44, -0.44, 1.50332),
    (6.8, -0.05, None),  # 15
    (-18.79, -0.33, 1.60384),
    (-2.94, -0.08, None),
    (-3.0, -0.55, 1.50332),
    (-85.84, -0.05, None),
    (-5.42, -0.38, 1.60384),  # 20
    (-11.87, -2.337205, None),  # 21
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

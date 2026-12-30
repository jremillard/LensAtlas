"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 2.05  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-65.99, 0.41, 1.60384),  # 1
    (25.92, 0.05, None),
    (12.47, 0.55, 1.50332),
    (-4.06, 0.11, None),
    (-3.24, 0.41, 1.5267),  # 5
    (-5.31, 0.05, None),
    (27.75, 0.55, 1.50332),
    (-4.33, 0.08, None),
    (-4.41, 0.41, 1.5267),
    (-7.07, 3.91, None),  # 10
    (15.06, 0.41, 1.5267),
    (9.05, 1.6, None),
    (-10.79, -1.6, "mirror"),
    (9.05, -0.41, 1.5267),
    (15.06, -3.91, None),  # 15
    (-7.07, -0.41, 1.5267),
    (-4.41, -0.08, None),
    (-4.33, -0.55, 1.50332),
    (27.75, -0.05, None),
    (-5.31, -0.41, 1.5267),  # 20
    (-3.24, -0.11, None),
    (-4.06, -0.55, 1.50332),
    (12.47, -0.05, None),
    (25.92, -0.41, 1.60384),
    (-65.99, -2.078944, None),  # 25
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

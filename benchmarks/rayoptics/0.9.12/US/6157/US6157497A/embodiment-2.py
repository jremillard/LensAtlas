"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 2.33  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (230.38, 0.58, 1.50332),  # 1
    (-3.66, 0.11, None),
    (-2.93, 0.38, 1.60384),
    (-4.4, 0.05, None),
    (12.74, 0.55, 1.50332),  # 5
    (-5.27, 0.05, None),
    (-8.29, 0.38, 1.60384),
    (-41.15, 4.25, None),
    (11.17, 0.33, 1.5267),
    (8.23, 1.53, None),  # 10
    (-10.78, -1.53, "mirror"),
    (8.23, -0.33, 1.5267),
    (11.17, -4.25, None),
    (-41.15, -0.38, 1.60384),
    (-8.29, -0.05, None),  # 15
    (-5.27, -0.55, 1.50332),
    (12.74, -0.05, None),
    (-4.4, -0.38, 1.60384),
    (-2.93, -0.11, None),
    (-3.66, -0.58, 1.50332),  # 20
    (230.38, -2.33508, None),  # 21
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

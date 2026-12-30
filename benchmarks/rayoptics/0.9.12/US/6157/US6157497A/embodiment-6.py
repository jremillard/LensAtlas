"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 2.29  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-12.83, 0.55, 1.50332),  # 1
    (-2.24, 0.38, 1.60384),
    (-5.05, 0.05, None),
    (10.57, 0.55, 1.50332),
    (-8.2, 0.38, 1.5267),  # 5
    (-12.32, 4.81, None),
    (8.99, 0.38, 1.5267),
    (7.56, 2.6, None),
    (-12.33, -2.6, "mirror"),
    (7.56, -0.38, 1.5267),  # 10
    (8.99, -4.81, None),
    (-12.32, -0.38, 1.5267),
    (-8.2, -0.55, 1.50332),
    (10.57, -0.05, None),
    (-5.05, -0.38, 1.60384),  # 15
    (-2.24, -0.55, 1.50332),
    (-12.83, -2.30558, None),  # 17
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

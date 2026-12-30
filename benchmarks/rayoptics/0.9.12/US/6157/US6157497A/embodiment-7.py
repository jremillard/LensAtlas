"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 2.29  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-7.12, 0.39, 1.48088),  # 1
    (-4.33, 0.04, None),
    (-34.6, 0.54, 1.48088),
    (-2.62, 0.35, 1.60384),
    (-7.75, 0.04, None),  # 5
    (5.78, 0.43, 1.48088),
    (-24.55, 4.43, None),
    (9.6, 0.33, 1.48088),
    (6.24, 1.1, None),
    (-10.01, -1.1, "mirror"),  # 10
    (6.24, -0.33, 1.48088),
    (9.6, -4.43, None),
    (-24.55, -0.43, 1.48088),
    (5.78, -0.04, None),
    (-7.75, -0.35, 1.60384),  # 15
    (-2.62, -0.54, 1.48088),
    (-34.6, -0.04, None),
    (-4.33, -0.39, 1.48088),
    (-7.12, -2.262645, None),  # 19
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

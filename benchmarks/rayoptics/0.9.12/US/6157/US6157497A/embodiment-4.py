"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 2.14  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (27.29, 0.52, 1.50332),  # 1
    (-2.91, 0.05, None),
    (-2.82, 0.33, 1.60384),
    (7.51, 0.08, None),
    (7.26, 0.55, 1.50332),  # 5
    (-7.27, 0.05, None),
    (24.14, 0.47, 1.60384),
    (-7.46, 5.4, None),
    (15.84, 0.33, 1.5267),
    (10.07, 1.14, None),  # 10
    (-11.18, -1.14, "mirror"),
    (10.07, -0.33, 1.5267),
    (15.84, -5.4, None),
    (-7.46, -0.47, 1.60384),
    (24.14, -0.05, None),  # 15
    (-7.27, -0.55, 1.50332),
    (7.26, -0.08, None),
    (7.51, -0.33, 1.60384),
    (-2.82, -0.05, None),
    (-2.91, -0.52, 1.50332),  # 20
    (27.29, -2.139691, None),  # 21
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

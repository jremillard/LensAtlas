"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 111.403  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (5471.605, 15.0, 1.50138),  # 1
    (272.29, 2.678, None),
    (277.567, 31.75, 1.56019),
    (-278.59, 0.5, None),
    (307.964, 38.658, 1.56019),  # 5
    (-321.548, 0.5, None),
    (-307.926, 28.172, 1.50138),
    (185.54, 116.871, None),
    (-6054.19, 45.0, 1.56019),
    (-326.561, 3.925, None),  # 10
    (-437.618, 18.547, 1.50138),
    (429.454, 3.774, None),
    (791.303, 28.999, 1.50138),
    (197.545, 13.348, None),
    (0.0, 170.0, 1.56019),  # 15
    (0.0, 10.0, None),
    (-600.094, -10.0, "mirror"),
    (0.0, -85.0, 1.56019),
    (0.0, 85.0, "mirror"),
    (0.0, 5.0, None),  # 20
    (0.0, 18.267, None),
    (-228.968, 15.0, 1.56019),
    (602.629, 1.0, None),
    (596.556, 39.12, 1.50138),
    (-193.759, 0.5, None),  # 25
    (-198.735, 15.599, 1.56019),
    (414.383, 1.371, None),
    (466.129, 43.827, 1.50138),
    (-250.352, 0.5, None),
    (607.92, 26.66, 1.50138),  # 30
    (-570.532, 0.5, None),
    (319.703, 24.752, 1.50138),
    (5248.17, 0.5, None),
    (150.926, 44.958, 1.50138),
    (-11154.64, 0.5, None),  # 35
    (6931.942, 15.0, 1.56019),
    (324.944, 0.5, None),
    (123.172, 38.693, 1.50138),
    (27743.95, 0.506, None),
    (-22043.85, 15.0, 1.56019),  # 40
    (73.84, 8.552, None),
    (103.2, 33.698, 1.50138),
    (346.408, 1.818, None),
    (217.213, 33.291, 1.56019),
    (1371.742, 15.0, None),  # 45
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

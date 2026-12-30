"""Lithography lens for 248 nm, NA 0.6, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 21.972, 1.50839),  # 1
    (-219.5343, 0.5, None),
    (418.1439, 22.903, 1.50839),
    (-372.1487, 55.092, None),
    (228.2689, 13.2, 1.50839),  # 5
    (92.9574, 20.901, None),
    (-242.8683, 13.2, 1.50839),
    (152.7388, 35.238, None),
    (-83.6596, 54.246, 1.50839),
    (-137.0918, 0.5, None),  # 10
    (-527.7039, 22.786, 1.50839),
    (-211.5084, 0.5, None),
    (305.1996, 39.999, 1.50839),
    (-309.0586, 0.5, None),
    (326.3851, 27.483, 1.50839),  # 15
    (-1029.3143, 0.5, None),
    (101.2218, 20.693, 1.50839),
    (90.6354, 39.144, None),
    (-267.5363, 13.2, 1.50839),
    (131.3186, 35.422, None),  # 20
    (-113.1086, 22.457, 1.50839),
    (-743.8803, 65.268, None),
    (0.0, 18.503, None),
    (-377.6071, 23.981, 1.50839),
    (-215.142, 0.5, None),  # 25
    (-2352.6425, 27.858, 1.50839),
    (-316.8095, 0.5, None),
    (500.0254, 36.719, 1.50839),
    (-566.9346, 0.5, None),
    (201.8472, 42.566, 1.50839),  # 30
    (1337.8302, 0.5, None),
    (196.1627, 32.164, 1.50839),
    (598.1194, 0.5, None),
    (139.3671, 50.074, 1.50839),
    (213.1926, 11.44, None),  # 35
    (9000.0, 54.04, 1.50839),
    (49.5517, 18.833, None),
    (48.0703, 20.415, 1.50839),
    (1571.0501, 15.203, None),  # 39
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
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))

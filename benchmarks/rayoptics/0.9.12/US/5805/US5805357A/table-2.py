"""Lithography lens with a concave mirror, 193 nm, NA 0.6, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (555.994, 20.0, 1.560194),  # 1
    (729.291, 0.5, None),
    (333.918, 20.0, 1.560194),
    (985.568, 0.5, None),
    (330.373, 22.384, 1.560194),  # 5
    (-476.963, 41.837, None),
    (-358.637, 20.0, 1.560194),
    (199.211, 21.596, None),
    (-244.073, 20.0, 1.560194),
    (645.547, 22.034, None),  # 10
    (-167.097, 25.269, 1.560194),
    (-702.581, 18.292, None),
    (-196.727, 23.587, 1.560194),
    (-189.086, 1.476, None),
    (-2889.795, 38.06, 1.560194),  # 15
    (-241.138, 0.5, None),
    (889.873, 33.956, 1.560194),
    (-486.862, 115.0, None),
    (0.0, -115.0, "mirror"),
    (-683.956, -20.0, 1.560194),  # 20
    (-398.742, -11.922, None),
    (-827.833, -25.379, 1.501375),
    (965.222, -70.0, None),
    (0.0, -100.0, 1.560194),
    (0.0, 100.0, "mirror"),  # 25
    (0.0, 2.0, None),
    (0.0, 12.0, 1.560194),
    (0.0, 25.802, None),
    (-245.802, 20.0, 1.560194),
    (-789.602, 3.853, None),  # 30
    (-621.462, -3.853, "mirror"),
    (-789.602, -20.0, 1.560194),
    (-245.802, -25.802, None),
    (0.0, -12.0, 1.560194),
    (0.0, -2.0, None),  # 35
    (0.0, -100.0, 1.560194),
    (0.0, -100.0, 1.560194),
    (0.0, -10.0, None),
    (0.0, -10.0, None),
    (-247.504, -43.599, 1.501375),  # 40
    (360.874, -4.625, None),
    (328.629, -24.769, 1.560194),
    (-537.148, -4.554, None),
    (-400.0, -35.0, 1.501375),
    (590.915, -0.5, None),  # 45
    (-222.033, -25.0, 1.501375),
    (-1399.535, -0.5, None),
    (-151.374, -25.173, 1.501375),
    (-523.965, -10.596, None),
    (799.139, -44.009, 1.560194),  # 50
    (-217.225, -2.5, None),
    (-244.374, -31.923, 1.560194),
    (3319.649, -0.5, None),
    (-200.174, -45.0, 1.560194),
    (13505.786, -17.0, None),  # 55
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

"""Lithography lens with a concave mirror, 193 nm, NA 0.6, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius, thickness, index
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
    (INF, -115.0, "mirror"),
    (-683.956, -20.0, 1.560194),  # 20
    (-398.742, -11.922, None),
    (-827.833, -25.379, 1.501375),
    (965.222, -70.0, None),
    (INF, -100.0, 1.560194),
    (INF, 100.0, "mirror"),  # 25
    (INF, 2.0, None),
    (INF, 12.0, 1.560194),
    (INF, 25.802, None),
    (-245.802, 20.0, 1.560194),
    (-789.602, 3.853, None),  # 30
    (-621.462, -3.853, "mirror"),
    (-789.602, -20.0, 1.560194),
    (-245.802, -25.802, None),
    (INF, -12.0, 1.560194),
    (INF, -2.0, None),  # 35
    (INF, -100.0, 1.560194),
    (INF, -100.0, 1.560194),
    (INF, -10.0, None),
    (INF, -10.0, None),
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


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805357A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))

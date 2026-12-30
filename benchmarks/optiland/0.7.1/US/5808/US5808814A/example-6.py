"""Lithography lens for 248 nm, NA 0.6, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 116.33  # of the object

ROWS = [  # radius, thickness, index
    (-9940.0, 21.075, 1.50839),  # 1
    (-248.4887, 8.198, None),
    (336.5503, 20.761, 1.50839),
    (-1124.2938, 0.788, None),
    (183.7585, 21.971, 1.50839),  # 5
    (1033.126, 0.5, None),
    (134.2105, 13.2, 1.50839),
    (87.401, 9.239, None),
    (137.9589, 13.2, 1.50839),
    (89.7449, 16.813, None),  # 10
    (-4452.5483, 13.2, 1.50839),
    (121.2519, 19.897, None),
    (-147.6844, 13.2, 1.50839),
    (1164.5237, 27.243, None),
    (-128.3377, 13.2, 1.50839),  # 15
    (-1059.8158, 11.076, None),
    (-240.4526, 20.904, 1.50839),
    (-151.4361, 0.736, None),
    (-990.5425, 24.776, 1.50839),
    (-234.0813, 0.5, None),  # 20
    (412.6743, 39.639, 1.50839),
    (-303.6065, 0.5, None),
    (259.0267, 37.787, 1.50839),
    (-670.6207, 0.5, None),
    (237.3712, 22.511, 1.50839),  # 25
    (627.5033, 0.5, None),
    (154.1542, 30.365, 1.50839),
    (106.385, 31.852, None),
    (-213.5493, 13.2, 1.50839),
    (128.0273, 27.7, None),  # 30
    (-147.8348, 15.548, 1.50839),
    (797.847, 33.038, None),
    (INF, 21.098, None),
    (-810.3877, 25.016, 1.50839),
    (-203.8756, 0.5, None),  # 35
    (446.1791, 30.359, 1.50839),
    (-489.3865, 0.5, None),
    (256.9021, 35.758, 1.50839),
    (-987.1242, 16.957, None),
    (-242.8093, 13.2, 1.50839),  # 40
    (-432.7711, 0.5, None),
    (297.6719, 38.256, 1.50839),
    (-445.5888, 0.5, None),
    (130.6978, 33.678, 1.50839),
    (467.2291, 0.5, None),  # 45
    (125.4406, 20.743, 1.50839),
    (181.591, 12.694, None),
    (-1066.6382, 37.762, 1.50839),
    (51.4183, 9.83, None),
    (50.2058, 26.738, 1.50839),  # 50
    (643.238, 15.465, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808814A/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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

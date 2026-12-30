"""Lithography lens for 248 nm, NA 0.6, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 114.25  # of the object

ROWS = [  # radius, thickness, index
    (734.3406, 21.818, 1.50839),  # 1
    (-340.2643, 0.5, None),
    (285.4038, 22.862, 1.50839),
    (-805.2878, 0.562, None),
    (200.3927, 22.916, 1.50839),  # 5
    (-5488.5929, 2.017, None),
    (175.9518, 13.2, 1.50839),
    (89.3671, 23.506, None),
    (-251.294, 13.2, 1.50839),
    (117.6377, 17.782, None),  # 10
    (-385.3813, 13.2, 1.50839),
    (202.4207, 45.924, None),
    (-91.0702, 37.285, 1.50839),
    (-127.3432, 1.121, None),
    (-328.0513, 21.515, 1.50839),  # 15
    (-189.7883, 0.5, None),
    (586.248, 32.616, 1.50839),
    (-361.8688, 0.5, None),
    (245.8447, 42.666, 1.50839),
    (-473.1517, 0.5, None),  # 20
    (264.6374, 23.142, 1.50839),
    (1048.3873, 0.5, None),
    (148.4737, 29.015, 1.50839),
    (103.0984, 32.942, None),
    (-206.3282, 13.2, 1.50839),  # 25
    (123.7969, 32.915, None),
    (-131.6399, 21.033, 1.50839),
    (7701.8857, 36.508, None),
    (INF, 16.112, None),
    (-464.5546, 22.943, 1.50839),  # 30
    (-196.3589, 0.5, None),
    (550.6776, 31.3, 1.50839),
    (-389.3637, 0.5, None),
    (267.449, 35.966, 1.50839),
    (-973.8704, 16.994, None),  # 35
    (-249.5509, 13.2, 1.50839),
    (-422.7325, 0.651, None),
    (292.4468, 39.221, 1.50839),
    (-482.4755, 0.5, None),
    (142.3114, 33.754, 1.50839),  # 40
    (562.9071, 0.5, None),
    (127.0463, 21.871, 1.50839),
    (203.4267, 12.627, None),
    (-1103.3518, 49.378, 1.50839),
    (49.2801, 10.479, None),  # 45
    (47.7728, 20.357, 1.50839),
    (657.3074, 15.455, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808814A/example-4")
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

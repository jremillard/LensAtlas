"""Projection lens for a rear projection monitor, 129.3 mm F/6, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 588.181  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.1921e-07, -1.4169e-10, 2.507e-14, 1.5959e-18, -1.2859e-21, 1.7603e-25),
    2: (-0.039547, 1.7534e-07, -4.2537e-10, 1.4729e-13, -7.6936e-17, -3.8396e-21, 1.9069e-24),
    3: (0.0, -2.6406e-08, -1.7369e-11, -2.4625e-14, 4.3962e-18, 6.4452e-21, -7.1142e-25),
    4: (0.0, 9.8219e-07, -1.6069e-11, 4.2475e-14, 1.6398e-16, -1.0201e-19, 3.5725e-23),
    11: (0.0, -1.2463e-06, -8.6149e-10, 9.7452e-14, 5.6548e-17, -3.5521e-20, 9.8697e-23),
    12: (-0.72657, -9.8197e-07, -1.5899e-10, -2.6721e-13, 1.0635e-16, 1.0765e-19, -7.0502e-24),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (157.2194, 7.5, 1.49378),  # 1
    (56.0462, 34.30089, None),
    (-241.6705, 6.0, 1.59495),
    (130747.3, 52.59224, None),
    (INF, 1.8569, None),  # 5
    (107.6616, 12.0, 1.83932),
    (-156.1136, 22.64923, None),
    (-217.9475, 3.2, 1.81264),
    (68.0229, 20.0, 1.48915),
    (-135.5349, 11.5, None),  # 10
    (-58.4417, 8.5, 1.49378),
    (-52.0916, 161.7321, None),
    (INF, 5.0, 1.49378),
    (-130.0, 10.00384, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[5:7], first=6))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[8:10], front=1.81264, first=9))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))

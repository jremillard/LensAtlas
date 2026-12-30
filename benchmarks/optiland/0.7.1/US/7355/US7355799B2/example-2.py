"""Projection lens, 13 elements, focal length 1, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (0.0, 0.014873, 0.010694, -0.0026547, -0.00021133, 0.00018337, -1.7529e-05, -2.3034e-06, 3.7216e-07, 3.0633e-09),
    2: (-0.8864, 0.018763, 0.006654, -0.0019959, 6.1157e-05, 1.4541e-05, -3.5051e-06, 1.8022e-06, -2.0381e-07, -3.1761e-09),
    16: (0.0, 0.0, 0.013509, 0.0, 4.4179e-05, 0.0, 0.00031645, 0.0, 5.5439e-05, 0.0),
    17: (0.0, 0.0, 0.013788, 0.0, 2.6242e-05, 0.0, -1.6683e-05, 0.0, 7.3269e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.091, 0.9959, 1.491),  # 1
    (-6.5821, 0.7978, None),
    (27.7521, 0.2988, 1.80517),
    (3.3337, 2.7599, None),
    (-12.0344, 0.249, 1.804),  # 5
    (2.622, 1.8151, 1.64769),
    (-2.4694, 0.249, 1.6779),
    (17.9516, 5.79, None),
    (INF, 1.4939, None),
    (INF, 0.9618, None),  # 10
    (3.7471, 0.5177, 1.84665),
    (21.0862, 1.2037, None),
    (-9.6146, 0.1618, 1.804),
    (2.4561, 0.9152, 1.497),
    (-4.6058, 0.0584, None),  # 15
    (-6.4691, 0.3785, 1.491),
    (-12.1238, 0.0249, None),
    (7.6396, 1.1041, 1.497),
    (-2.0514, 0.1681, 1.834),
    (5.125, 1.1679, 1.497),  # 20
    (-3.9486, 0.025, None),
    (12.2053, 1.1992, 1.48749),
    (-3.586, 3.2746, None),
    (INF, 1.4939, 1.835),
    (INF, 3.5231, 1.5168),  # 25
    (INF, 0.001184314, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7355799B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

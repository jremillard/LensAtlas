"""Wide projection television lens with a cooled tube, F/0.91, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 819.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.8, -1.0048e-06, -3.8854e-10, -6.1692e-13, 1.3487e-16),
    2: (-11422.8, -8.5072e-07, -7.2955e-10, -1.9378e-14, 1.8982e-17),
    3: (0.706, -8.2494e-07, 2.0845e-09, -1.8454e-12, 7.6402e-16),
    4: (-8.4248, -3.7132e-07, 1.2314e-10, -5.0054e-14, 1.6347e-16),
    5: (-0.1266, -4.8809e-06, -2.9551e-09, 2.441772e-12, -1.7595e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (69.9918, 15.348, 1.4936),  # 1
    (1321.65, 24.744, None),
    (71.9865, 22.5, 1.4936),
    (-97.0798, 29.38, None),
    (-51.7639, 1.97, 1.4936),  # 5
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),
    (INF, 12.5, 1.5403),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))

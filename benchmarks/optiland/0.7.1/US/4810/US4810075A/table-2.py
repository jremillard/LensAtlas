"""Wide projection television lens with a cooled tube, F/0.91, table 2. Optiland 0.7.1.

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
    1: (-1.9171, -1.02e-06, -3.7916e-10, -6.1651e-13, 1.3506e-16),
    2: (-53575.5, -8.451e-07, -7.185e-10, -1.956e-14, 1.6043e-17),
    3: (0.6733, -8.302e-07, 2.103e-09, -1.8471e-12, 7.3673e-16),
    4: (-7.4915, -3.9955e-07, 1.2045e-10, -6.7691e-14, 1.4311e-16),
    5: (-0.08958, -4.92989e-06, -3.11e-09, 2.2378e-12, -1.4784e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (71.2596, 14.968, 1.4936),  # 1
    (1764.882, 25.837, None),
    (74.14, 20.5, 1.4936),
    (-96.279, 30.65, None),
    (-54.432, 1.97, 1.4936),  # 5
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),
    (INF, 12.5, 1.5403),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-2")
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

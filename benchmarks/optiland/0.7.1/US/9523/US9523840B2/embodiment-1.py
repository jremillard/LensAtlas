"""Miniature camera lens, 4 elements, 3.313 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.1967, 0.0003881, 0.0002969, -1.044e-05, 0.0),
    2: (0.1471, 0.00779, -0.0003024, 0.0006836, 0.0),
    6: (0.051, -0.0004225, 0.0001756, -0.0003422, 0.0),
    7: (-2.5091, 0.01039, 0.001169, -0.000728, 0.0),
    8: (-3.7936, 0.01336, 0.0005753, -0.000455, 0.0),
    9: (0.0, 0.06805, -0.01624, 0.004816, -0.0005549),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.555, 0.5, 1.5346),  # 1
    (2.594, 1.976, None),
    (6.167, 1.968, 1.4875),
    (-3.616, 0.0, None),
    (INF, 0.844, None),  # 5
    (2.927, 1.981, 1.5346),
    (-2.234, 0.1, None),
    (-1.66, 0.606, 1.6142),
    (-17.286, 2.688, None),
    (INF, 0.735, 1.5168),  # 10
    (INF, 0.104, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9523840B2/embodiment-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

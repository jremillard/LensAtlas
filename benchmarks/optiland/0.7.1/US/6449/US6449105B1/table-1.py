"""Camera lens, 2 elements, 3.893 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.15, 0.008595, -0.0007889, 0.0003349, -2.114e-05),
    2: (0.7534, 0.02955, 0.08024, -0.1174, 0.09262),
    5: (2873.0, -0.03217, 0.002247, 0.008691, -0.01068),
    6: (-0.3463, 0.002609, 0.006617, -0.002343, 0.0002555),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.13, 1.5, 1.583),  # 1
    (1.41, 0.8, None),
    (INF, 0.2, None),
    (INF, 0.4, None),
    (-76.84, 1.8, 1.491),  # 5
    (-1.45, 0.4, None),
    (INF, 2.0, None),
    (INF, 0.95, 1.52),
    (INF, 1.777781, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6449105B1/table-1")
    lens.surfaces.add(index=0, thickness=distance)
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[4]
out["element_2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
print(json.dumps(out))

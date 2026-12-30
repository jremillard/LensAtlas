"""Camera lens, 4 elements, 2.932 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.169, -0.0394, 0.0509, -0.0903),
    5: (-1.06, 0.227, 0.219, -0.414),
    6: (0.625, -0.0105, -0.0311, 0.00996),
    9: (-4100.0, 0.0802, -0.0636, 0.00691),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.132, 0.2, 1.58),  # 1
    (INF, 0.273, 1.474),
    (INF, 0.461, 1.474),
    (INF, 0.02, 1.47),
    (1.306, 0.835, None),  # 5
    (3.298, 0.2, 1.58),
    (INF, 0.5, 1.474),
    (INF, 0.18, 1.58),
    (18.311, 0.719, None),
    (INF, -6.8e-05, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-16")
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

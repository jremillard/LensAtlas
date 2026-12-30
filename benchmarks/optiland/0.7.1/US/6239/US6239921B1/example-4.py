"""Camera lens, 5 elements, 5.55 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.002116, -6.8934e-05, -2.1582e-05),
    9: (0.0, -0.00089304, 1.1368e-05, -7.8938e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-70.857, 1.0, 1.5251),  # 1
    (3.302, 2.51, None),
    (7.737, 1.925, 1.85),
    (-15.335, 2.393, None),
    (INF, 1.243, None),  # 5
    (-5.496, 0.75, 1.7985),
    (11.968, 3.132, 1.7725),
    (-6.447, 0.1, None),
    (9.647, 1.976, 1.5251),
    (-16.176, 1.339, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 3.231676, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-4")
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

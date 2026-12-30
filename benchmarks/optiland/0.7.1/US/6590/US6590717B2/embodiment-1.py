"""Blue-laser disc objective of three lenses, NA 0.85, f 2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.043332, 0.03917135, 0.008884507, -0.00343969, 0.006070736, -0.003002026),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.06, 1.62, 1.53017),  # 1
    (-3.06, 0.4, 1.72949),
    (-29.0, 1.0, None),
    (1.402969, 1.931, 1.77855),
    (INF, 0.15, None),  # 5
    (INF, 0.1, 1.61736),
    (INF, 0.0002351, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6590717B2/embodiment-1")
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

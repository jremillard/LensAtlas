"""Two-lens phone camera lens. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.989835, 0.000130777, 0.0469131, -0.0595449, 0.0318246),
    2: (2.652753, 0.0706296, -0.7512, 3.15965, -7.80125),
    4: (0.0, -0.132464, 0.315963, -0.0281043, 0.747579),
    5: (-1.991559, -0.174528, -0.0395452, 0.0548341, -0.0570755),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.42888, 0.8, 1.583),  # 1
    (1.06418, 0.258407, None),
    (INF, 0.113172, None),
    (-3.05437, 1.5, 1.491),
    (-1.01521, 2.311178, None),  # 5
    (INF, 0.5, 1.5168),
    (INF, 0.5, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813095B2/embodiment-1")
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

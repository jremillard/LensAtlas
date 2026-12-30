"""Wide-angle lens, 4 elements, 0.241 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.012  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-895953.0, 8.97834, 68.8544, -3527.64, 41293.9, -168946.0),
    4: (-30.009, 893.183, -194671.0, 38732700.0, -4002190000.0, 176454000000.0),
    9: (-0.083468, 15.4201, 5184.77, -715389.0, 49992800.0, -806671000.0),
    13: (-1093.23, -76.1975, 7215.42, -429188.0, 12839700.0, -149959000.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.1789, 0.066, 1.63048),  # 1
    (INF, 0.1, 2.1042),
    (INF, 0.045, 1.52),
    (0.1309, 0.102, None),
    (INF, 0.0, 1.59),  # 5
    (INF, 0.0, 1.5168),
    (INF, 0.1, 2.1042),
    (INF, 0.109, 1.52),
    (-0.1437, 0.03, None),
    (INF, 0.0, 1.5101),  # 10
    (INF, 0.1, 1.5168),
    (INF, 0.065, 1.52),
    (-0.6293, 0.03, None),
    (INF, 0.5, 1.5168),
    (INF, 0.024549, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12455436B2/example-9")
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

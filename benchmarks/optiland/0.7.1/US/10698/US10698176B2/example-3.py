"""Wide-angle lens, 4 elements, 3.43 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.85  # um
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.03292, -0.006212, 0.0006366, -0.0002551),
    4: (-37.85, -0.04559, 0.001281, 0.0005121, -0.0001314),
    6: (0.0, -0.008737, -0.0008015, 0.0004828, -0.0001575),
    7: (-0.5635, 0.01666, 0.005997, -0.002079, 0.0002052),
    8: (0.0, -0.03981, 0.02222, -0.006237, 0.0008093),
    9: (0.0, -0.03398, 0.01484, -0.003135, 0.0003924),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.0, 0.389, 1.5348),  # 1
    (1.971, 1.435, None),
    (101.839, 1.048, 1.5348),
    (-7.834, 1.015, None),
    (INF, 0.991, None),  # 5
    (2.533, 1.75, 1.5348),
    (-2.039, 0.109, None),
    (-4.078, 0.814, 1.6503),
    (6.987, 0.6, None),
    (INF, 0.21, 1.5168),  # 10
    (INF, 3.612, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10698176B2/example-3")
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

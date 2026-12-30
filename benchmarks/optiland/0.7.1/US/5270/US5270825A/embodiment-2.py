"""Telephoto lens, 3 elements, 1 mm, f/14.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6
    4: (0.0, -0.14089, 5.5469, -3713.5),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0072, None),  # 1
    (INF, 0.0362, 1.51633),
    (INF, 0.1183, None),
    (0.2077, 0.0821, 1.713),
    (-2.3524, 0.0644, None),  # 5
    (-0.3082, 0.0532, 1.7552),
    (0.1928, 0.1193, None),
    (0.7072, 0.0687, 1.5927),
    (-0.4648, 0.1132, None),
    (INF, 0.0362, 1.51633),  # 10
    (INF, 0.440079, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270825A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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

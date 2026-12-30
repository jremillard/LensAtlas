"""Telephoto lens, 5 elements, 1 mm, f/5.3. Optiland 0.7.1.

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
    6: (0.0, 0.10209, 2.9207, -188.85),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0101, None),  # 1
    (INF, 0.0338, 1.51633),
    (INF, 0.1387, None),
    (INF, 0.0274, 1.51633),
    (INF, 0.0947, None),  # 5
    (-0.516, 0.0338, 1.6516),
    (0.2372, 0.0609, 1.71736),
    (0.4516, 0.1827, None),
    (1.7262, 0.1218, 1.734),
    (-0.5382, 0.0169, None),  # 10
    (-51.7006, 0.1691, 1.744),
    (-0.297, 0.044, 1.78472),
    (-1.4354, 0.0271, None),
    (INF, 0.0605, 1.51633),
    (INF, 1.534758, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270825A/embodiment-1")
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

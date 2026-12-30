"""Zoom lens, 11 elements, 18.577 to 28.763 mm, f/3.45 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (0.566, 0.5, 4.374, 3.496304),
    2: (0.507, 4.433, 0.5, 3.502952),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, 1.1857e-05, 2.5e-07),
}  # fmt: skip


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, 3.2, None),  # 5
        (INF, 1.0, 1.79952),
        (INF, d7, None),
        (11.8473, 3.9754, 1.51633),
        (31.4715, d9, None),
        (INF, 6.9537, 1.54869),  # 10
        (INF, 1.2, None),
        (-15.8268, 0.8, 1.883),
        (19.5676, d13, None),
        (INF, 2.827, 1.72916),
        (-14.559, 0.2, None),  # 15
        (40.627, 2.5, 1.72916),
        (-70.113, 0.2, None),
        (9.56, 2.9503, 1.72916),
        (38.3084, 0.97, 1.84666),
        (11.3011, 1.87, None),  # 20
        (INF, 10.5, 1.54869),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5007719A/embodiment-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

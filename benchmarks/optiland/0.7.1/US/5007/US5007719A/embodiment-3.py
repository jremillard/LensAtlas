"""Zoom lens, 6 elements, 18.425 to 28.41 mm, f/3.45 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d7, d11, d20
    1: (4.892, 1.425, 4.068, 3.5),
    2: (3.792, 6.093, 0.5, 3.5),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, 0.00010722, -9.5978e-06),
    18: (0.0, 7.507e-05, -5.0025e-07),
}  # fmt: skip


def rows(d5, d7, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, d5, None),  # 5
        (10.7743, 3.07, 1.51633),
        (20.1979, d7, None),
        (INF, 9.4002, 1.54869),
        (INF, 1.2, None),
        (-17.8926, 0.8, 1.883),  # 10
        (18.493, d11, None),
        (INF, 1.7972, 1.72916),
        (-26.5428, 0.2, None),
        (19.3551, 2.5, 1.72916),
        (-36.2672, 0.2, None),  # 15
        (12.4338, 2.9503, 1.72916),
        (INF, 0.7016, 1.84666),
        (18.4298, 1.87, None),
        (INF, 10.5, 1.54869),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5007719A/embodiment-3")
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

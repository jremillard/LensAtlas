"""Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (13.99, 1.0, 22.508, 36.044076),
    2: (24.891, 1.0, 12.074, 64.430013),
    3: (33.709, 1.0, 3.2, 104.962564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (0.0, -2.6718e-05, -1.052e-07, -3.6923e-12, -2.3644e-13, 1.6385e-15, 8.0357e-20, 0.0),
    6: (0.0, -2.896e-05, -1.7707e-07, 4.7075e-10, -3.0757e-12, 1.2678e-14, 0.0, 1.7989e-21),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-399.243, 2.0, 1.74),  # 1
        (380.981, 0.83, None),
        (44.781, 5.0, 1.48749),
        (-3060.443, d4, None),
        (26.97, 5.0, 1.71736),  # 5
        (20.178, 4.934, None),
        (-122.681, 10.345, 1.48749),
        (-22.846, d8, None),
        (INF, d9, None),
        (-32.592, 3.0, 1.7552),  # 10
        (-24.059, 1.571, None),
        (-25.05, 1.0, 1.72),
        (-249.468, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

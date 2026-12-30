"""Projection lens of a rangefinder, 3 elements, 10 to 15.5 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.49  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.315, 9.035, 10.609163),
    2: (3.316, 7.76, 10.590585),
    3: (4.876, 6.199, 10.563133),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 8.8004e-05, 1.1053e-06, 1.0553e-08),
    3: (0.0, 0.0012665, -4.5753e-05, 1.0995e-06),
    5: (0.0, -0.0010343, 3.2423e-05, -1.4015e-06),
    6: (0.0, 0.000591, 3.945e-05, -1.063e-06),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (11.985, 2.925, 1.49241),  # 1
        (-50.324, d2, None),
        (-9.721, 1.0, 1.58423),
        (7.328, d4, None),
        (5.813, 10.5, 1.49241),  # 5
        (-11.558, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341186A/light-projection-3")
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

"""Zoom lens, 6 elements, 24 to 51 mm, f/4.3 to 9.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (6.11, 5.996209),
    2: (3.57, 13.362796),
    3: (0.75, 30.746753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.000438512, -6.90752e-06, 1.17444e-08, -8.86181e-09, 0.0),
    10: (0.0, 0.000152858, 6.30021e-07, 2.69504e-07, -1.03726e-08, 1.19202e-10),
    11: (0.0, -9.30986e-06, 2.89676e-06, -6.32871e-09, -9.44449e-10, 7.62569e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (10.219, 1.2, 1.581439),  # 1
        (13.571, 1.27, None),
        (-14.868, 0.9, 1.84666),
        (-40.303, 0.9, None),
        (INF, 1.15, None),  # 5
        (-60.171, 1.3, 1.5247),
        (-170.146, 0.3, None),
        (20.055, 2.65, 1.522494),
        (-9.17, d9, None),
        (-36.514, 1.85, 1.5247),  # 10
        (-34.22, 4.95, None),
        (-7.533, 1.1, 1.712995),
        (-27.829, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-11")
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

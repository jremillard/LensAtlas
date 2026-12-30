"""Zoom lens, 12 elements, 28.7 to 81.264 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d25
    1: (43.407, 0.612, 37.187056),
    2: (11.673, 6.011, 50.459716),
    3: (0.015, 11.411, 63.747723),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.0305e-06, 4.379e-09, -2.885e-12, 2.8756e-15),
}  # fmt: skip


def rows(d8, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (49.845, 2.2, 1.834),  # 1
        (22.683, 6.39, None),
        (82.827, 3.0, 1.49171),
        (82.827, 1.81, None),
        (-587.732, 1.5, 1.834),  # 5
        (40.256, 2.63, None),
        (37.865, 3.5, 1.84666),
        (246.554, d8, None),
        (40.026, 3.05, 1.7725),
        (135.262, 0.15, None),  # 10
        (26.75, 3.42, 1.713),
        (80.526, 2.0, None),
        (INF, 0.5, None),
        (26.924, 3.06, 1.713),
        (70.067, 2.27, None),  # 15
        (-181.905, 1.55, 1.84666),
        (17.03, 2.49, None),
        (62.353, 2.83, 1.63636),
        (-35.393, d19, None),
        (-36.772, 2.18, 1.59551),  # 20
        (-33.951, 0.81, None),
        (-97.544, 2.0, 1.8061),
        (42.127, 0.67, None),
        (43.779, 3.0, 1.62004),
        (-97.032, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571031A/example-5")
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

"""Zoom lens, 12 elements, 55 to 194 mm, f/3.72 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d22
    1: (1.5759, 21.50538, 38.50002),
    2: (33.55799, 1.66215, 63.15804),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    15: (0.0, -6.1491e-09, -9.4702e-12, 2.9961e-14, -3.002e-15, 1.1891e-17),
}  # fmt: skip


def rows(d3, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (51.02481, 1.4, 1.75692),  # 1
        (31.48045, 7.51878, 1.5168),
        (-152.65341, d3, None),
        (-88.08894, 2.87459, 1.84666),
        (-24.67927, 1.2, 1.6968),  # 5
        (69.33417, 2.22689, None),
        (-33.7756, 1.2, 1.772789),
        (467.93979, d8, None),
        (49.62686, 4.30672, 1.518601),
        (-63.09478, 0.8, None),  # 10
        (INF, 1.0, None),
        (70.71528, 5.82118, 1.603001),
        (-23.46641, 1.2, 1.80384),
        (150.0, 0.0, 10001.0),
        (150.0, 0.1, None),  # 15
        (20.55443, 4.36333, 1.603001),
        (77.58508, 11.78884, None),
        (27.9154, 1.2, 1.804109),
        (11.5277, 5.28546, 1.60342),
        (-34.4836, 2.21402, None),  # 20
        (-16.26388, 2.0, 1.748099),
        (153.5842, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123422B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

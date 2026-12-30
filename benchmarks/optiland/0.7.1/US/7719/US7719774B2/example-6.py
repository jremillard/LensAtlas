"""Zoom lens, 9 elements, 6.63 to 44.37 mm, f/3.41 to 4.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.28, 13.05, 6.15, 4.18),
    2: (5.68, 6.95, 12.7, 4.99),
    3: (12.52, 1.85, 13.65, 3.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.42732e-05, -2.68713e-08, -3.70576e-10, 2.33544e-12),
    4: (0.0, -0.000585214, 3.55846e-05, -7.7962e-07, 6.21999e-09),
    5: (0.286, -0.000763152, 4.21741e-05, -2.59939e-07, 1.70717e-08),
    11: (-0.783, 3.23319e-05, 8.85408e-06, 1.44538e-06, 7.70421e-10),
    12: (0.0, 0.000578909, 7.07219e-06, 2.01554e-06, 6.51954e-09),
    16: (0.0, 7.79852e-05, 1.06241e-05, -6.34354e-07, 1.43679e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (17.454, 0.8, 1.84666),  # 1
        (12.865, 3.88, 1.59201),
        (-58.235, d3, None),
        (-125.071, 0.9, 1.83481),
        (7.28, 1.86, None),  # 5
        (-42.769, 0.7, 1.883),
        (10.119, 0.21, None),
        (8.75, 1.79, 1.94595),
        (30.74, d9, None),
        (INF, -0.1, None),  # 10
        (5.514, 2.47, 1.58313),
        (-19.113, 0.1, None),
        (8.251, 1.73, 1.762),
        (-15.102, 0.4, 1.74077),
        (3.763, d15, None),  # 15
        (18.149, 1.89, 1.7432),
        (-82.182, d17, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7719774B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))

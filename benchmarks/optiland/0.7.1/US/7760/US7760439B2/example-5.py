"""Zoom lens, 5 elements, 4.3 to 12.2 mm, f/3 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (8.314, 1.4, 2.525),
    2: (3.2, 6.705, 1.596),
    3: (1.4, 9.84, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00123, -4.9e-05, 2.2e-06, -4.13e-08),
    3: (0.0, 0.0002, -4.12e-05, 4.99e-06, -1.92e-07),
    5: (0.0, -0.000817, -0.00037, 0.000212, -6.7e-05),
    7: (0.0, 0.0104, 0.000921, 0.000527, -0.00011),
    8: (0.0, 0.00106, -0.000134, 1.23e-05, -9.04e-08),
    9: (0.0, 0.00605, -0.000384, 2.29e-05, -2.4e-08),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-9.056, 0.8, 1.53048),  # 1
        (6.929, 1.91, 1.5834),
        (28.038, d3, None),
        (INF, 0.1, None),
        (3.171, 1.342, 1.85335),  # 5
        (-6.828, 1.183, 1.72284),
        (2.898, d7, None),
        (45.88, 1.926, 1.53048),
        (-4.449, d9, None),
        (INF, 0.5, 1.5168),  # 10
        (INF, 0.5, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7760439B2/example-5")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

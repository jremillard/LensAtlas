"""Zoom lens, 6 elements, 7.73 to 22.25 mm, f/2.79 to 5.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.41, 5.53, 4.22, 0.941357),
    2: (5.49, 13.57, 2.46, 0.947647),
    3: (1.09, 20.41, 1.9, 0.952567),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-150.0, -5.15e-05, 5.05e-06, -9.65e-08, 6.88e-10),
    2: (-1.0, 8.34e-05, 9.68e-06, -1.61e-07, 1.42e-09),
    6: (-1.0, -0.00014, -3.17e-06, 3.24e-07, -1.37e-08),
    7: (-14.7733, 0.000289, 6.05e-06, 6.3e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (250.0, 1.0, 1.8047),  # 1
        (6.956, 1.88, None),
        (10.872, 1.96, 1.84666),
        (30.711, d4, None),
        (INF, 0.3, None),  # 5
        (6.365, 2.04, 1.58332),
        (-25.596, 0.15, None),
        (16.784, 1.75, 1.883),
        (-6.434, 0.91, 1.68893),
        (4.273, d10, None),  # 10
        (26.416, 2.05, 1.57965),
        (-22.234, d12, None),
        (INF, 0.8, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663809B2/embodiment-1")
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

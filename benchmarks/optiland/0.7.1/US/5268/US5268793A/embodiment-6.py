"""Zoom lens, 8 elements, 40.1 to 5.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (22.167, 1.4, 6.5, 1.7, 4.819889),
    2: (16.704, 6.864, 2.736, 5.464, 4.819965),
    3: (1.2, 22.367, 5.836, 2.364, 4.820023),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00027349, 6.6979e-06, -4.6715e-08, 1.4142e-09),
    17: (0.0, 0.00042905, 3.8602e-07, 5.4619e-07, -1.9667e-08),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (22.839, 1.2, 1.8335),  # 1
        (16.052, 1.0, None),
        (17.635, 3.7, 1.7725),
        (412.745, d4, None),
        (-75.466, 1.0, 1.7725),  # 5
        (5.795, 2.4, None),
        (15.566, 1.9, 1.8335),
        (28.154, d8, None),
        (INF, d9, None),
        (12.563, 2.7, 1.7725),  # 10
        (352.623, 0.1, None),
        (10.451, 2.7, 1.713),
        (16.305, 0.8, None),
        (454.188, 1.1, 1.8335),
        (11.123, 0.9, None),  # 15
        (15.178, 2.4, 1.64),
        (-28.847, d17, None),
        (INF, 4.84, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268793A/embodiment-6")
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

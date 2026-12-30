"""Zoom lens, 11 elements, 4.3 to 41.97 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.6, 10.5, 4.65, 2.92, 1.778352),
    2: (5.55, 5.55, 2.11, 5.45, 1.782705),
    3: (10.5, 0.6, 5.07, 2.49, 1.789041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.32915, -0.00015951, -4.6769e-07, 6.9515e-09, 1.3521e-10),
    17: (-1.0107, -0.00013575, -1.1488e-07, 4.2422e-08, 1.6307e-09),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (30.695, 1.0, 1.84666),  # 1
        (14.698, 4.7, 1.6779),
        (-80.893, 0.17, None),
        (11.465, 2.21, 1.58913),
        (24.815, d5, None),  # 5
        (23.515, 0.5, 1.883),
        (4.124, 2.0, None),
        (-5.063, 0.5, 1.6968),
        (5.938, 1.75, 1.84666),
        (-33.949, d10, None),  # 10
        (7.755, 1.96, 1.8061),
        (199.841, 0.9, None),
        (INF, 0.9, None),
        (15.573, 0.5, 1.84666),
        (4.679, 2.85, 1.48749),  # 15
        (123.72, d16, None),
        (9.162, 2.22, 1.58313),
        (-13.243, 0.5, 1.84666),
        (-19.062, d19, None),
        (INF, 3.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606202B2/example-5")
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

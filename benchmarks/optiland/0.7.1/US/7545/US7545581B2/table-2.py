"""Zoom projection lens, 13 elements, 15.93 to 30.81 mm, f/2.29 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d21, d25
    1: (25.57, 34.07, 0.4922002),
    2: (8.6, 47.36, 0.4797895),
    3: (1.07, 58.78, 0.4589577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-19.025, 5.2119e-05, -1.05056e-07, 6.14188e-10, -1.87554e-12, 4.05243e-15),
    16: (-22.6029, 2.51165e-05, 4.88938e-09, -1.99229e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (50.887, 2.0, 1.8061),  # 1
        (13.798, 5.43, None),
        (-331.371, 1.84, 1.713),
        (26.839, 4.84, 1.7552),
        (-108.172, 4.78, None),  # 5
        (-14.114, 7.08, 1.8042),
        (-33.941, 0.2, None),
        (988.991, 2.57, 1.8045),
        (-64.114, d9, None),
        (28.159, 6.07, 1.497),  # 10
        (-110.424, 0.23, None),
        (38.88, 4.18, 1.497),
        (206.915, 6.58, None),
        (-33.87, 1.07, 1.788),
        (21.455, 4.68, 1.58313),  # 15
        (-229.966, 0.21, None),
        (34.855, 6.31, 1.5168),
        (-29.433, 0.29, None),
        (-436.35, 1.2, 1.8042),
        (20.695, 7.93, 1.48749),  # 20
        (-31.056, d21, None),
        (-100.0, 3.0, 1.8042),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545581B2/table-2")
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

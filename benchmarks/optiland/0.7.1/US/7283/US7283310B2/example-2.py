"""Zoom lens, 10 elements, 7.843 to 39.635 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 20.01, 8.69, 1.98),
    2: (9.57, 8.14, 8.91, 5.16),
    3: (18.65, 1.5, 20.02, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.149, -1.22308e-08, 8.10316e-09, -5.55681e-09),
    12: (-10.109, 3.71688e-11, 2.51887e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (29.488, 1.0, 1.84666),  # 1
        (19.156, 3.6, 1.6779),
        (-390894.267, d3, None),
        (177.797, 0.85, 1.883),
        (9.237, 2.0, None),  # 5
        (2214.408, 0.8, 1.72916),
        (14.895, 1.2, None),
        (13.788, 2.2, 1.84666),
        (60.326, d9, None),
        (INF, 1.0, None),  # 10
        (10.975, 2.3, 1.6935),
        (-33.341, 0.1, None),
        (5.712, 2.5, 1.497),
        (10.692, 0.01, 1.56384),
        (10.692, 0.8, 1.84666),  # 15
        (4.3, d16, None),
        (11.921, 2.2, 1.48749),
        (-10407.303, d18, None),
        (INF, 0.95, 1.54771),
        (INF, 0.6, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7283310B2/example-2")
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

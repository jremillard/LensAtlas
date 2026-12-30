"""Video lens, 10 elements, 1 to 5.7 mm, f/1.85 to 2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.15, 1.91, 0.82, 0.6276565),
    2: (1.21, 0.85, 0.35, 1.102739),
    3: (1.83, 0.23, 0.82, 0.6251994),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.058659, 0.006902, -0.018357),
    17: (0.0, -0.020948, 0.046502, -0.19803),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (10.3624, 0.1393, 1.80518),  # 1
        (2.92, 0.5738, 1.60311),
        (-10.6103, 0.0328, None),
        (2.4791, 0.3525, 1.804),
        (7.9121, d5, None),  # 5
        (17.0692, 0.082, 1.883),
        (0.8441, 0.3624, None),
        (-1.2503, 0.082, 1.51742),
        (1.2503, 0.2787, 1.84666),
        (-1196.2576, d10, None),  # 10
        (INF, 0.1967, None),
        (1.6027, 0.4918, 1.58313),
        (-9.9063, d13, None),
        (2.5343, 0.082, 1.84666),
        (1.0621, 0.0516, None),  # 15
        (1.2989, 0.623, 1.58313),
        (-2.104, 0.8197, None),
        (INF, 0.918, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-2")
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

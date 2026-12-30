"""Zoom projection lens, 10 elements, 9.8 to 14.7 mm, f/1.87 to 2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d9, d11, d17
    1: (29.24, 8.11, 2.0),
    2: (12.05, 11.6, 9.21),
    3: (2.1, 13.43, 15.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.32859e-05, -8.11028e-08, 1.41788e-10, -1.0729e-13, 0.0),
    4: (-0.25, 2.34623e-05, -1.30777e-07, -3.14295e-12, 2.80373e-13, -8.04964e-16),
    15: (0.0, 1.65945e-05, 2.54507e-08, 1.74618e-10, -4.8135e-13, 0.0),
}  # fmt: skip


def rows(d9, d11, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (48.694, 2.5, 1.84666),  # 1
        (20.683, 4.51, None),
        (28.277, 3.5, 1.525),
        (18.851, 9.95, None),
        (575.0, 8.0, 1.84666),  # 5
        (-27.987, 1.3, 1.7725),
        (32.291, 10.57, None),
        (51.018, 4.83, 1.60342),
        (-228.638, d9, None),
        (40.049, 3.36, 1.56732),  # 10
        (-227.153, d11, None),
        (INF, 14.61, None),
        (-18.571, 1.2, 1.84666),
        (-133.221, 4.0, 1.6935),
        (-25.798, 1.19, None),  # 15
        (-138.368, 6.5, 1.497),
        (-19.451, d17, None),
        (29.262, 5.12, 1.497),
        (638.584, 5.0, None),
        (INF, 27.6, 1.5168),  # 20
        (INF, 3.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667898B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

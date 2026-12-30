"""Zoom lens, 14 elements, 7.41 to 73.97 mm, f/3.43 to 5.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d16, d26, d30, d32
    1: (0.92, 16.36, 4.2, 5.22, 1.04512),
    2: (14.68, 3.0, 5.48, 17.29, 1.061532),
    3: (19.19, 0.5, 18.1, 7.17, 1.076702),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.000185391, -2.43083e-06, -7.94612e-09),
    18: (0.0, -3.3897e-05, -2.63181e-08, 0.0),
    24: (0.0, 0.000476221, 1.26398e-06, 3.8931e-08),
    27: (0.0, 1.37369e-05, -2.17983e-06, 0.0),
    28: (0.0, 2.26354e-06, -3.5579e-06, 4.00382e-08),
}  # fmt: skip


def rows(d6, d16, d26, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (35.516, 0.8, 1.84666),  # 1
        (21.159, 0.31, None),
        (21.888, 2.99, 1.4875),
        (244.645, 0.2, None),
        (24.403, 2.46, 1.70724),  # 5
        (200.353, d6, None),
        (-61.699, 0.8, 1.87957),
        (8.736, 2.37, None),
        (INF, 10.5, None),
        (INF, 1.37, None),  # 10
        (-10.602, 0.7, 1.70144),
        (25.766, 0.23, None),
        (28.977, 1.66, 1.84666),
        (-20.746, 0.2, None),
        (-4476.156, 0.6, 1.87275),  # 15
        (11211.315, d16, None),
        (INF, 0.5, None),
        (7.986, 4.0, 1.56625),
        (41.008, 2.26, None),
        (9.072, 3.54, 1.497),  # 20
        (-6.982, 0.7, 1.84666),
        (381.521, 1.31, None),
        (-23.246, 3.14, 1.883),
        (17.164, 0.5, None),
        (11.797, 1.74, 1.59701),  # 25
        (-142.882, d26, None),
        (26.736, 5.0, 1.53048),
        (-12.687, 0.5, None),
        (-13.062, 1.0, 1.883),
        (-37.956, d30, None),  # 30
        (INF, 1.36, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369326B2/example-2")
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

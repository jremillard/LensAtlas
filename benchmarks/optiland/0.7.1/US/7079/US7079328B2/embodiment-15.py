"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 4.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (12.4258, 3.0, 3.0558),
    2: (6.9489, 4.1809, 7.3519),
    3: (2.0, 7.2377, 9.2439),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00043597, -1.6456e-06, 1.0643e-08),
    3: (0.0, -0.00026427, -1.8889e-07, 1.8385e-07),
    6: (0.0, -0.00076973, -3.9503e-07, -3.2204e-07),
    16: (0.0, 0.00072127, -1.1524e-05, 1.7886e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-13.97, 8.3, 1.5091),  # 1
        (INF, 0.9, None),
        (-7.37, 2.0, 1.4875),
        (49.37, d4, None),
        (INF, 0.0, None),  # 5
        (38.07, 1.68, 1.4875),
        (-9.39, 2.25, None),
        (20.5, 2.39, 1.4875),
        (-8.65, 0.1, None),
        (-19.81, 1.83, 1.4875),  # 10
        (-6.7, 1.1, 1.7234),
        (-11.2, d12, None),
        (-242.43, 1.3, 1.7552),
        (4.89, d14, None),
        (14.89, 2.3, 1.5182),  # 15
        (-8.1, 0.58, None),
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),
        (INF, 0.3, None),
        (INF, 0.75, 1.5163),  # 20
        (INF, 1.19, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/embodiment-15")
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

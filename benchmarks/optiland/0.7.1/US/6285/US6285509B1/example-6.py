"""Projection zoom lens for a liquid crystal projector, 11 elements, 48.5 to 61.98 mm, f/1.8 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d19, d23
    1: (13.04, 17.21, 13.52, 1.19, 11.0507),
    2: (6.99, 21.36, 11.64, 4.96, 11.0573),
    3: (0.94, 27.09, 7.66, 9.26, 11.0653),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.68125e-05, 8.14595e-07, 1.79175e-10, -4.1837e-14, 4.65227e-17),
}  # fmt: skip


def rows(d6, d11, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (81.929, 3.0, 1.49171),  # 1
        (38.341, 42.39, None),
        (-56.184, 2.17, 1.51633),
        (71.853, 3.19, None),
        (91.614, 5.65, 1.80518),  # 5
        (-663.987, d6, None),
        (100.455, 7.45, 1.6968),
        (-114.417, 13.84, None),
        (125.432, 9.8, 1.7859),
        (-38.383, 1.73, 1.84666),  # 10
        (4321.736, d11, None),
        (-45.896, 1.73, 1.48749),
        (85.746, d13, None),
        (-173.697, 8.69, 1.6968),
        (-36.426, 2.73, None),  # 15
        (-35.647, 2.6, 1.84666),
        (-56.491, 3.64, None),
        (1434.323, 5.47, 1.65844),
        (-130.021, d19, None),
        (97.619, 7.73, 1.63854),  # 20
        (-458.62, 14.0, None),
        (INF, 45.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285509B1/example-6")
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

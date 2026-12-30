"""Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled). Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (147.65, 37.25, 10.83957),
    2: (20.18, 173.59, 13.90982),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 6.9378e-07, 4.8263e-07, -6.2736e-10, -9.8347e-11, 1.3585e-12, -3.2037e-14, 4.713e-16, -2.0994e-18),
    2: (-0.0009, -5.3754e-07, 1.8091e-07, 9.2254e-10, 1.43e-10, -7.3938e-13, -1.3288e-13, 1.3059e-15, 1.8288e-18),
    6: (-0.0001, 0.0, -9.6071e-08, 0.0, 3.8198e-10, 0.0, -1.2292e-13, 0.0, 1.3759e-16),
    7: (0.0001, 0.0, 1.4916e-06, 0.0, 6.635e-10, 0.0, -5.3838e-13, 0.0, 8.354e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-230.6, 14.86, 1.51),  # 1
        (69.8, 21.62, None),
        (105.0, 31.07, 1.81),
        (220.4, d4, None),
        (INF, -7.91, None),  # 5
        (59.6, 39.37, 1.57),
        (-122.5, 3.86, None),
        (-572.8, 39.57, 1.86),
        (94.1, 19.3, 1.84),
        (70.3, d10, None),  # 10
        (190.4, 42.46, 1.51),
        (-260.9, 19.3, None),
        (INF, 9.65, 1.52),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6972908B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))

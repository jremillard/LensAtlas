"""Zoom lens, 7 elements, 24.61 to 115.91 mm, f/5.7 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d11, d14
    1: (0.5, 0.67, 1.8, 11.12, 5.00686),
    2: (1.17, 2.46, 6.2, 4.94, 24.4474),
    3: (4.6, 4.95, 7.97, 0.68, 69.18398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.170015, 0.000171792, 1.41692e-06, -2.57341e-08, 4.58596e-10),
    12: (-1.76958, -4.78996e-06, 1.77733e-06, -3.73138e-08, 2.01449e-10),
}  # fmt: skip


def rows(d4, d6, d7, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (12.153, 1.8, 1.517417),  # 1
        (20.182, 0.92, None),
        (-21.339, 0.7, 1.84666),
        (843.303, d4, None),
        (29.055, 2.2, 1.592701),  # 5
        (-23.991, d6, None),
        (INF, d7, None),
        (-8.608, 1.3, 1.48749),
        (-14.68, 0.85, None),
        (33.77, 3.2, 1.48749),  # 10
        (-10.39, d11, None),
        (-9.137, 0.05, 1.52421),
        (-12.196, 1.5, 1.696797),
        (-438.425, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6429978B2/example-1")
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

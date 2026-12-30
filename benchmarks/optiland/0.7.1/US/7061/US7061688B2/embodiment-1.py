"""Zoom lens, 8 elements, 8.01 to 22.44 mm, f/3.6 to 5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d8, d17, d19
    1: (21.36, 17.08, 0.007108),
    2: (3.19, 33.24, 0.015875),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.05322, 0.000252995, 1.57792e-05, -1.34109e-07, -5.63211e-10),
    15: (-0.36562, 0.000407598, 1.15722e-05, 2.57739e-07, 2.01375e-10),
}  # fmt: skip


def rows(d8, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.302, 3.3, 1.48749),  # 1
        (-299.754, 0.15, None),
        (33.287, 1.0, 1.8348),
        (7.146, 3.95, None),
        (-58.669, 1.0, 1.8348),  # 5
        (17.887, 0.5, None),
        (13.141, 2.55, 1.84665),
        (87.615, d8, None),
        (INF, 0.6, None),
        (10.032, 2.4, 1.816),  # 10
        (-284.129, 1.83, None),
        (-17.07, 1.6, 1.80517),
        (17.91, 0.41, None),
        (59.017, 2.55, 1.60969),
        (-22.201, 0.3, None),  # 15
        (24.376, 2.2, 1.5168),
        (-43.523, d17, None),
        (INF, 1.1, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061688B2/embodiment-1")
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
print(json.dumps(out))

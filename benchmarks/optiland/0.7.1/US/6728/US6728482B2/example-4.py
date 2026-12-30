"""Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2 to 3.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d10, d15, d17, d19
    1: (1.5, 11.012, 1.496, 3.226, 0.750703),
    2: (3.255, 4.659, 7.489, 1.831, 0.751654),
    3: (1.5, 1.072, 12.982, 1.68, 0.752753),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.00011455958, 0.0, -3.3371789e-07, 0.0, 1.6291474e-08, 0.0, 0.0),
    8: (0.0, 0.00011930738, 0.0, -4.1125994e-05, 0.0, 9.3638465e-07, -2.2174114e-08, 0.0),
    10: (0.0, -6.2127445e-05, 0.0, 1.4433401e-05, 0.0, -2.3787289e-07, 0.0, 0.0),
    15: (0.0, 0.0015502859, 0.0, 4.773883e-05, 0.0, 4.2055482e-06, 0.0, 1.7243267e-07),
    16: (0.0, -0.0017058224, 0.0, 7.6334079e-05, 0.0, -1.4552475e-05, 0.0, 6.9411194e-07),
    17: (0.0, 8.8231293e-05, 0.0, -1.8063594e-05, 0.0, 7.0394395e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (24.847, 0.8, 1.85026),  # 1
        (9.507, 1.2, None),
        (18.529, 1.878, 1.522),
        (37.877, 0.8, None),
        (INF, 8.2, 1.84666),  # 5
        (INF, d6, None),
        (-23.84, 0.8, 1.522),
        (5.612, 0.5, None),
        (6.897, 2.3, 1.84666),
        (17.332, d10, None),  # 10
        (INF, 0.65, None),
        (6.16, 6.0, 1.7545),
        (-6.615, 0.01, 1.514),
        (-6.615, 0.969, 1.84666),
        (29.536, d15, None),  # 15
        (-31.13, 4.2, 1.5251),
        (-5.934, d17, None),
        (INF, 1.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728482B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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

"""Camera lens, 5 elements, 5.08 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0032151, -6.1776e-05, -2.6559e-05),
    9: (0.0, -0.00030193, 7.0895e-05, 1.3241e-06),
    10: (0.0, 0.002531, 1.8889e-05, 7.9656e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-19.703, 1.0, 1.5251),  # 1
    (3.283, 3.321, None),
    (13.385, 1.77, 1.85),
    (-12.871, 2.615, None),
    (INF, 1.0, None),  # 5
    (7.317, 2.546, 1.7725),
    (-6.841, 0.75, 1.75),
    (5.573, 2.042, None),
    (6.103, 2.502, 1.5251),
    (-8.403, 0.554, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 1.999998, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

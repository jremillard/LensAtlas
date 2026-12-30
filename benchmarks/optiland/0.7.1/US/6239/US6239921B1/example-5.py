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
    1: (0.0, 0.001267, -5.2617e-05, 9.7357e-07),
    2: (0.0, 0.00030439, -5.5298e-06, -1.6566e-05),
    9: (0.0, -0.0010163, 1.5447e-05, -1.4079e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-39.997, 1.732, 1.5251),  # 1
    (3.628, 3.104, None),
    (7.864, 2.111, 1.85),
    (-19.144, 2.661, None),
    (INF, 1.199, None),  # 5
    (-6.265, 0.75, 1.7985),
    (10.028, 3.138, 1.7725),
    (-6.424, 0.317, None),
    (6.4, 1.981, 1.5251),
    (1633.346, 1.607, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 1.998608, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-5")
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

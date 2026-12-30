"""Camera lens, 4 elements, 3.03 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.00363, 0.00626, -0.104, 0.562, 0.393, -9.48, 21.0),
    5: (3.01, 0.177, 0.215, 0.622, 1.07, -6.8, -0.654),
    6: (-118.0, -0.202, 0.016, -0.022, -0.0763, -0.0135, 0.206),
    9: (99.4, -0.062, -0.0565, 0.0145, 0.000253, -0.00464, -0.000295),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.865, 0.269, 1.5071),  # 1
    (INF, 0.152, 1.4874),
    (INF, 0.213, 1.4996),
    (INF, 0.138, 1.5071),
    (1.337, 0.591, None),  # 5
    (14.221, 0.066, 1.5071),
    (INF, 0.499, 1.595),
    (INF, 0.371, 1.5071),
    (18.481, 0.899, None),
    (INF, 0.019082, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-13")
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

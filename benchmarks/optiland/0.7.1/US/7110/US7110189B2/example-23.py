"""Camera lens, 3 elements, 26 mm, f/4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.137298, -0.000181546, 3.13616e-06, -3.2668e-07, 1.76654e-10),
    5: (-0.447648, 0.000219958, -3.88999e-08, 3.44795e-08, -5.24999e-10),
    6: (-1.04407, 0.000204183, 6.64471e-07, -2.16711e-08, 1.16418e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.416, 2.25, 1.492),  # 1
    (7.999, 2.17, None),
    (INF, 3.0, None),
    (INF, 2.93, 1.492),
    (-8.381, 4.8, None),  # 5
    (-18.574, 1.7, 1.492),
    (35.969, 12.67852, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-23")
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

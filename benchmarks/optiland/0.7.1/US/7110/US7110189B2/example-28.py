"""Camera lens, 3 elements, 26 mm, f/4. Optiland 0.7.1.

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
    1: (-0.90287, 9.45503e-05, 3.8744e-06, -2.23497e-07, 2.4262e-10),
    5: (0.489654, 0.00010787, 1.38545e-05, -6.42605e-07, 1.52545e-08),
    6: (0.0, -0.000111225, -3.69047e-06, 2.35183e-08, -2.63644e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.945, 2.4, 1.492),  # 1
    (5.393, 5.0, None),
    (INF, 0.43, None),
    (19.726, 3.38, 1.492),
    (-7.945, 3.74, None),  # 5
    (-13.032, 1.1, 1.492),
    (44.24, 15.99676, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-28")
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

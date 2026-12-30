"""Camera lens, 3 elements, 15 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.710506, -0.000329454, -3.83906e-05, -5.63134e-06, 3.45353e-08),
    6: (-0.23321, -0.000801799, 0.00010956, -1.34086e-05, 5.87336e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.123, 1.44, 1.492),  # 1
    (5.98, 0.94, None),
    (INF, 1.2, None),
    (20.032, 2.69, 1.603),
    (-5.166, 1.42, None),  # 5
    (-3.924, 1.2, 1.492),
    (-184.399, 0.1, None),
    (INF, 2.0, 1.516),
    (INF, 6.574717, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-11")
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

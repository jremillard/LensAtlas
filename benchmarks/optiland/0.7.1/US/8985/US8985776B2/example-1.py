"""Projection lens, 6 elements, 17.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.01201, 6.774e-05, -4.524e-06, 2.294e-07, -3.23e-09),
    2: (-0.000645, 0.0001098, 6.549e-05, 2.996e-06, -7.275e-09),
    6: (-2.916, -0.001426, 4.43e-05, 3.259e-06, 5.272e-09),
    7: (-0.08798, 0.0002561, 3.505e-06, 5.538e-07, 1.652e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.05, 6.571, 1.63191),  # 1
    (4.107, 1.6, None),
    (27.608, 2.76, 1.713),
    (-3.916, 0.5, 1.6398),
    (INF, 1.37, None),  # 5
    (-5.82, 2.97, 1.49176),
    (-7.27, 0.36, None),
    (-48.56, 3.4, 1.618),
    (-8.547, 0.5, None),
    (INF, 0.7, 1.51007),  # 10
    (INF, 12.15, None),
    (15.478, 2.0, 1.84666),
    (26.07, 1.5, None),
    (INF, 0.62, 1.51007),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8985776B2/example-1")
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

"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.244687, 8.5863e-07, -6.74626e-09, -4.41147e-11, 7.1805e-13),
    8: (3.636485, -7.4776e-07, 5.39439e-09, 7.69728e-12, 1.178e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.272, 7.169, 1.816),  # 1
    (106.754, 2.389, 1.84666),
    (36.422, 0.302, None),
    (13.763, 2.346, 1.84666),
    (10.051, 10.028, None),  # 5
    (-8.947, 2.006, 1.84666),
    (-11.554, 0.223, None),
    (-92.732, 2.287, 1.84666),
    (165.714, 5.59, 1.816),
    (-20.605, 28.572, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.007251285, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-67")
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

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
    8: (1.699649, -3.52644e-07, 5.95386e-10, -1.52788e-12, 1.05899e-13),
    10: (-0.010017, 4.96471e-07, -1.89235e-09, -2.3471e-12, 3.64297e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.177, 7.05, 1.816),  # 1
    (109.628, 2.194, 1.84666),
    (35.145, 0.329, None),
    (13.236, 2.337, 1.84666),
    (9.863, 10.272, None),  # 5
    (-8.791, 1.923, 1.84666),
    (-11.287, 0.386, None),
    (-87.953, 2.284, 1.84666),
    (178.235, 5.628, 1.816),
    (-20.483, 27.223, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.173735, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-85")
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

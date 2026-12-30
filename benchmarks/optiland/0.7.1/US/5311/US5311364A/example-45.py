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
    1: (-0.018088, -8.4225e-07, 1.13202e-09, -9.25894e-12, -3.4644e-14),
    10: (-0.034427, 1.4312e-06, -4.64287e-09, 3.09905e-11, -3.5802e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.446, 6.824, 1.816),  # 1
    (133.444, 2.244, 1.81597),
    (38.06, 0.1, None),
    (14.797, 2.691, 1.847),
    (10.395, 10.663, None),  # 5
    (-9.235, 2.041, 1.847),
    (-12.17, 0.1, None),
    (-86.64, 1.945, 1.81639),
    (103.205, 5.181, 1.82512),
    (-20.118, 28.904, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.007089509, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-45")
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

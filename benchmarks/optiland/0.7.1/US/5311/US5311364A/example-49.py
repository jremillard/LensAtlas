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
    3: (0.141786, 4.22518e-07, 5.67333e-09, 1.93463e-10, -1.88519e-13),
    4: (-0.065006, -4.96803e-06, 9.9559e-09, 1.20542e-11, 5.6528e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.182, 7.526, 1.816),  # 1
    (97.062, 2.986, 1.84666),
    (39.594, 0.1, None),
    (16.478, 2.569, 1.84666),
    (10.971, 10.126, None),  # 5
    (-8.805, 2.099, 1.84666),
    (-11.302, 0.1, None),
    (-109.81, 2.171, 1.84666),
    (121.5, 5.292, 1.816),
    (-20.939, 26.704, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.134874, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-49")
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

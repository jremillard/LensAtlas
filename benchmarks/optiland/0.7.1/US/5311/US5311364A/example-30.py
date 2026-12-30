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
    1: (-0.015876, -8.60148e-07, 2.41887e-09, -9.31686e-12, -1.51407e-13),
    4: (-0.034171, -2.67962e-06, -7.22367e-09, -4.12487e-12, 7.25781e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.211, 7.359, 1.816),  # 1
    (122.656, 2.94, 1.8106),
    (39.019, 0.1, None),
    (15.852, 2.425, 1.847),
    (10.687, 10.073, None),  # 5
    (-8.813, 1.89, 1.847),
    (-11.241, 0.1, None),
    (-80.2, 1.984, 1.80317),
    (101.338, 5.294, 1.82129),
    (-20.222, 27.289, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.103565, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-30")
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

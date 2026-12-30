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
    5: (0.02791, 6.38719e-06, 4.48568e-08, 2.32266e-10, 3.17292e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.904, 7.301, 1.816),  # 1
    (97.465, 2.552, 1.84144),
    (35.495, 0.1, None),
    (15.116, 2.448, 1.847),
    (10.582, 10.414, None),  # 5
    (-8.766, 1.943, 1.847),
    (-11.155, 0.1, None),
    (-80.988, 1.893, 1.8117),
    (109.602, 5.227, 1.81928),
    (-20.275, 27.468, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.017923, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-11")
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

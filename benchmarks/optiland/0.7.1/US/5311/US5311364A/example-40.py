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
    1: (-0.034325, -1.6654e-06, 2.21745e-09, -2.91556e-11, 6.45751e-15),
    8: (13.300293, -2.68862e-06, 1.40694e-08, -9.51671e-11, 3.74453e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.493, 6.792, 1.816),  # 1
    (120.633, 2.944, 1.84666),
    (42.972, 0.1, None),
    (15.067, 2.831, 1.84666),
    (10.072, 10.987, None),  # 5
    (-9.592, 2.334, 1.84666),
    (-12.975, 0.1, None),
    (-97.373, 1.684, 1.84666),
    (201.454, 5.128, 1.816),
    (-19.373, 26.68, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.092569, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-40")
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

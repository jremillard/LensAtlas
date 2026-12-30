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
    6: (0.002157, -3.48432e-06, 1.83188e-09, -3.67833e-10, -4.08177e-12),
    10: (-0.004193, 1.74326e-07, -4.90269e-10, 3.14068e-12, 2.19955e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.109, 7.054, 1.816),  # 1
    (108.746, 2.183, 1.84666),
    (34.857, 0.401, None),
    (13.185, 2.324, 1.84666),
    (9.837, 10.277, None),  # 5
    (-8.757, 1.915, 1.84666),
    (-11.211, 0.462, None),
    (-85.264, 2.289, 1.84666),
    (180.635, 5.645, 1.816),
    (-20.398, 27.076, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.167233, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-88")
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

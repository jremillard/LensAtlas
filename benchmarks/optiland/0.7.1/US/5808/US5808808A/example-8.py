"""Wide-angle lens, 4 elements, 20.05 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.2315e-07, -6.9333e-09, 1.0829e-11, -2.9832e-14),
    6: (0.0, 9.6497e-05, 4.0701e-07, -1.6259e-09, -9.5513e-12),
    8: (0.0, 7.9854e-05, -8.2164e-08, 6.2832e-11, 1.5176e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.8109, 12.02, 1.801),  # 1
    (9.5754, 16.964, None),
    (INF, 0.9, None),
    (12.3405, 4.279, 1.84666),
    (7.3893, 4.388, 1.6516),  # 5
    (-23.2374, 11.898, None),
    (-8.6983, 2.0, 1.497),
    (-13.7022, 7.081548, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-8")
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

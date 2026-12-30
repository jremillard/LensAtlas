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
    8: (10.542519, -2.08168e-06, 5.05388e-09, 6.92412e-12, 8.64832e-13),
    10: (-0.03396, 1.98952e-06, -1.33608e-08, 8.78627e-12, 4.08485e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.18, 6.765, 1.816),  # 1
    (133.962, 1.892, 1.83899),
    (38.742, 0.1, None),
    (13.778, 2.746, 1.847),
    (10.067, 10.419, None),  # 5
    (-10.154, 2.209, 1.847),
    (-13.859, 0.1, None),
    (-93.882, 2.191, 1.78937),
    (95.067, 5.388, 1.82274),
    (-20.316, 28.699, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.119227, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-87")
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

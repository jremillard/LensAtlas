"""Camera lens, 6 elements, 151.4 mm, f/4.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -5.54e-07, -4.067e-09, 8.787e-12, -1.641e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.59, 10.72, 1.7725),  # 1
    (109.66, 3.09, None),
    (-158.8, 5.27, 1.72151),
    (32.75, 3.55, None),
    (260.16, 2.05, 1.58144),  # 5
    (38.41, 8.58, 1.8061),
    (-77.98, 4.21, None),
    (INF, 5.27, None),
    (-2010.91, 6.11, 1.5927),
    (-36.54, 2.28, None),  # 10
    (-32.66, 3.16, 1.841),
    (-272.83, 90.87205, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770508A/example-2")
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

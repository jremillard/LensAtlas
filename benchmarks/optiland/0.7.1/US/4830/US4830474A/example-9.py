"""Camera lens, 6 elements, 36.77 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    10: (0.0, -0.003013, -2.207e-05, 4.169e-07, 2.947e-09, -1.751e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.23, 2.48, 1.7725),  # 1
    (78.71, 0.89, None),
    (-49.21, 1.32, 1.62004),
    (23.47, 1.74, None),
    (-72.98, 3.56, 1.7725),  # 5
    (-25.46, 1.77, None),
    (INF, 2.4, None),
    (21.92, 2.1, 1.834),
    (-92.5, 1.47, None),
    (-25.32, 1.43, 1.71736),  # 10
    (24.99, 1.58, None),
    (-23.41, 3.66, 1.6935),
    (-12.89, 27.85149, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830474A/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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

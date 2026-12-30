"""Dot projector lens, 2 lenses, 3.25 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.783, 0.11124, -0.43057, -0.81028, 9.9211, -46.702, 96.371, -81.338),
    2: (5.2408, 0.65729, -0.9866, 59.24, -626.64, 4416.9, -15872.0, 32887.0),
    3: (2.7881, 0.11759, -0.30969, 24.76, -309.82, 2630.0, -11458.0, 25222.0),
    4: (-0.0511, 0.0041869, -0.0020027, 0.058219, -0.26558, 0.64642, -0.76412, 0.35579),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9845, 1.3511, 1.53),  # 1
    (1.4806, 0.2723, None),
    (-0.8439, 1.2766, 1.72),
    (-0.9779, 0.05, None),
    (INF, 1000.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11143843B2/example-4")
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

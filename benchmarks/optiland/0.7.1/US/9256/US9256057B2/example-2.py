"""Projection lens, 12 elements, 16.37 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.95e-06, -1.88e-07, -6.49e-09, 2.97e-10),
    15: (4.423444, 4.9e-05, 4.49e-08, -1.42e-08, 3.97e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.88278, 3.39, 1.626),  # 1
    (INF, 0.1, None),
    (50.40875, 1.8, 1.589),
    (17.52816, 5.7, None),
    (INF, 1.8, 1.488),  # 5
    (23.09288, 4.87, None),
    (-41.2732, 1.2, 1.806),
    (55.10397, 6.33, None),
    (-213.807, 4.03, 1.581),
    (-26.4586, 0.1, None),  # 10
    (26.92007, 3.91, 1.648),
    (175.6295, 24.08, None),
    (INF, 6.99, None),
    (80.0, 2.33, 1.515),
    (-27.3385, 0.1, None),  # 15
    (-138.107, 3.7, 1.497),
    (-10.6385, 0.6, 1.785),
    (73.32054, 2.27, None),
    (-31.28, 0.8, 1.7),
    (31.28, 5.38, 1.497),  # 20
    (-22.5295, 0.1, None),
    (300.0, 5.42, 1.847),
    (-21.9708, 24.85, None),
    (INF, 15.0, 1.516),
    (INF, 0.65, 1.488),  # 25
    (INF, 1.5, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9256057B2/example-2")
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

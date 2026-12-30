"""Projection lens for a television tube, 52.316 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.415e-06, -7.08e-09, -4.775e-12, 3.735e-15, 5.048e-18, -2.692e-21),
    2: (0.0, -6.248e-06, -7.671e-09, 2.534e-12, 6.306e-15, 1.267e-18, -5.136e-21),
    3: (0.0, 5.296e-06, -2.697e-10, -9.926e-13, -8.221e-16, 3.187e-19, 4.292e-22),
    4: (-1.0, 7.332e-06, 1.898e-09, -3.766e-12, -4.147e-15, -3.303e-19, 6.676e-21),
    7: (0.0, -3.003e-06, 5.538e-09, -2.06e-11, 1.968e-14, 6.235e-17, -6.921e-20),
    8: (0.01, 6.215e-07, 4.076e-09, -1.625e-12, 2.7e-15, 1.292e-17, 6.352e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.829, 7.0, 1.492),  # 1
    (116.974, 4.477, None),
    (-46.309, 6.0, 1.492),
    (-75.814, 0.531, None),
    (49.712, 13.956, 1.589),  # 5
    (-92.068, 13.438, None),
    (-152.677, 7.0, 1.492),
    (-50.458, 16.088, None),
    (-26.7, 4.0, 1.517),
    (-42.5, 1.94, 1.412),  # 10
    (INF, 12.7, 1.527),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-6")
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

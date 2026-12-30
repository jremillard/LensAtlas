"""Camera lens, 8 elements, 26.06 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.46254e-05, -5.56469e-07, 5.71488e-09, -1.90619e-10),
    14: (0.0, 0.000130813, -3.50965e-07, 5.51796e-08, -7.69857e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.718, 2.85, 1.854),  # 1
    (28.191, 0.7, 1.7888),
    (7.936, 2.26, None),
    (-23.765, 0.7, 1.56732),
    (55.698, 0.1, None),  # 5
    (20.822, 0.6, 1.68893),
    (11.777, 1.83, 1.883),
    (-139.566, 1.2, None),
    (INF, 1.2, None),
    (27.121, 2.36, 1.734),  # 10
    (-8.707, 0.6, 1.54814),
    (36.884, 1.1, None),
    (-18.0, 1.0, 1.861),
    (-25.049, 14.581, None),
    (INF, 1.4, 1.51633),  # 15
    (INF, 0.76, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12360341B2/example-9")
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

"""Camera lens, 6 elements, 22.99 mm, f/2.55. Optiland 0.7.1.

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
    10: (0.0, 4.68271e-05, -7.49722e-08, 3.11817e-09, -1.79903e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-23.416, 1.0, 1.54814),  # 1
    (128.083, 0.1, None),
    (23.801, 1.74, 1.883),
    (-44.679, 0.8, None),
    (INF, 3.81, None),  # 5
    (-9.949, 0.8, 1.80518),
    (26.658, 2.78, 1.883),
    (-24.229, 0.1, None),
    (270.532, 3.23, 1.854),
    (-15.271, 10.99, None),  # 10
    (-11.494, 1.2, 1.48749),
    (-24.356, 6.474, None),
    (INF, 1.3, 1.5168),
    (INF, 0.499613, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599500B2/embodiment-3")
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

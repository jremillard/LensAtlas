"""Camera lens, 6 elements, 17 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000273421, 9.5762e-06, -5.17927e-07, 4.42696e-08, -1.46086e-09, 2.35256e-11),
    10: (0.0, 0.000138887, -5.0777e-06, 0.0, 0.0, 0.0, 0.0),
    11: (11.77417, 0.000626999, 1.153e-05, -2.66704e-07, 1.30462e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.439, 0.7, 1.55332),  # 1
    (11.871, 2.65, None),
    (-18.019, 0.61, 1.64769),
    (8.316, 2.48, 1.883),
    (-21.55, 0.9, None),  # 5
    (INF, 1.11, None),
    (12.474, 2.65, 1.883),
    (-8.112, 0.5, 1.68893),
    (11.685, 1.48, None),
    (-17.538, 1.0, 1.80625),  # 10
    (-19.9, 11.493, None),
    (INF, 1.4, 1.51633),
    (INF, 0.699293, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845572B2/example-8")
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

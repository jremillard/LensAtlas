"""Wide-angle lens, 4 elements, 16.085 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.4996e-05, -7.074e-08, 3.479e-11, 2.8106e-14),
    2: (0.0, 4.6106e-05, 9.3818e-08, 1.1243e-09, -4.6402e-12),
    6: (0.0, 0.00011463, -3.2515e-07, 1.6769e-08, -3.156e-10),
    8: (0.0, 4.656e-05, 5.6073e-07, -6.1941e-09, 3.1651e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.448, 3.559, 1.51728),  # 1
    (12.4791, 28.039, None),
    (INF, 0.9, None),
    (12.0167, 4.807, 1.84666),
    (6.6074, 6.895, 1.6779),  # 5
    (-71.6695, 11.8, None),
    (-9.5672, 2.0, 1.497),
    (-13.9833, 7.029752, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-6")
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

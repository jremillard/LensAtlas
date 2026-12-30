"""Camera lens, 5 elements, 14.998 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.815, -0.0006459, -5.056e-06, -3.758e-09, 2.225e-09, -9.047e-11),
    2: (0.149, -0.0009153, -8.228e-06, 1.335e-08, 4.669e-09, -3.13e-10),
    9: (-4.667, -0.001885, -8.22e-06, 1.75e-06, -1.099e-07, 3.997e-09),
    10: (-7.876, -0.0001707, -7.27e-05, 5.164e-06, -1.965e-07, 2.063e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.5243, 2.2269, 1.6),  # 1
    (6.8709, 2.0045, None),
    (INF, 5.0315, None),
    (10.6992, 2.9685, 1.62),
    (59.6242, 1.148, None),  # 5
    (10.5775, 4.237, 1.62),
    (-13.6655, 3.7994, 1.73),
    (99.987, 2.1659, None),
    (-27.447, 4.3991, 1.69),
    (50.4412, 0.5941, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.5084, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-19")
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

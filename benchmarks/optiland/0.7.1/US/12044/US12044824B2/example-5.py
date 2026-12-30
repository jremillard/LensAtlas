"""Camera lens, 4 elements, 12.53 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.64  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.5133, -0.0011443, -0.00038845, -3.2641e-07, -4.5596e-07, -2.1935e-07, 0.0, 0.0),
    2: (112.1, -0.0084367, 0.0030221, -0.00061763, 7.3314e-05, 6.649e-06, 0.0, 0.0),
    4: (87.432, -0.0029873, 0.0032988, -0.00067119, 4.4376e-05, 0.0, 0.0, 0.0),
    5: (-65.006, 0.010491, 0.0041503, -0.001344, 0.00019066, -4.1246e-05, 6.5378e-06, 0.0),
    6: (-89.215, -0.016225, 0.0040956, -0.0019003, 6.3204e-05, -9.8689e-06, -5.4519e-06, 2.6996e-06),
    7: (-4.1668, -0.011197, 0.0093753, -0.0056353, 0.0014149, -0.00018265, 1.2577e-05, 1.4566e-06),
    8: (-77.356, -0.0073363, 0.0050996, -0.0028643, 0.00070702, -9.9242e-05, 8.255e-06, 2.9139e-07),
    9: (59.547, -0.0023201, 0.00056418, -0.00010888, -2.5467e-05, 2.1084e-05, -3.6229e-06, 2.4714e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.185, 2.219, 1.54),  # 1
    (-20.332, 0.015, None),
    (INF, 0.291, None),
    (19.255, 2.147, 1.66),
    (8.873, 0.485, None),  # 5
    (8.611, 1.179, 1.54),
    (2.707, 0.403, None),
    (16.449, 2.443, 1.54),
    (-17.518, 0.749, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 3.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12044824B2/example-5")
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

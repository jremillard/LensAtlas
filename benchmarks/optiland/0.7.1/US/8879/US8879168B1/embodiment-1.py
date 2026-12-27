"""US8879168B1/embodiment-1: miniature camera lens, 4 elements, 1.6 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.6 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (1.836, 0.354, (1.544, 55.9)),
    (-3.809, 0.167, None),
    (-14.578, 0.255, (1.634, 23.8)),
    (6.967, 0.087, None),  # 5
    (-1.176, 0.573, (1.544, 55.9)),
    (-0.473, 0.05, None),
    (1.344, 0.369, (1.634, 23.8)),
    (0.5, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.3274, -9.4059e-02, -1.8379e+00, 5.2451e+00, -3.1032e+01, 0.0, 0.0, 0.0),
    3: (-1.0, -1.1439e+00, -8.3102e-01, 1.763e-01, 1.1498e+00, 0.0, 0.0, 0.0),
    4: (10.0, -1.9074e+00, 8.3705e-01, -3.8869e+01, 2.245e+02, -3.2168e+02, 0.0, 0.0),
    5: (-90.0, -7.122e-01, 1.3308e+00, -9.1289e-01, -1.5698e+00, 0.0, 0.0, 0.0),
    6: (-5.3421, -2.6272e-01, 4.8404e+00, -7.6619e+00, -2.1763e+01, 8.8738e+01, -1.1142e+02, 4.6554e+01),
    7: (-1.9395, -3.7834e-01, 1.3641e+00, -5.2469e+00, 1.2705e+01, -1.1792e+01, 3.6291e+00, 0.0),
    8: (-39.488, 3.0136e-01, -1.2162e+00, 1.4877e+00, -8.6813e-01, 6.5819e-02, 1.1454e-01, -2.8314e-02),
    9: (-5.3443, -8.2354e-02, -1.13e-01, 1.8295e-01, -1.3073e-01, 4.9965e-02, -1.1058e-02, 1.1206e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879168B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

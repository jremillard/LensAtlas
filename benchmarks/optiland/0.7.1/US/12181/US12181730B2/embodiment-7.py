"""US12181730B2/embodiment-7: telephoto lens, 5 elements, 15.01 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.01 / 3.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.731, None),  # 1: stop
    (3.99, 1.446, (1.544, 56)),
    (-12.728, 0.152, None),
    (22.232, 0.468, (1.584, 28.2)),
    (2.629, 0.563, None),  # 5
    (-11.314, 0.918, (1.544, 56)),
    (-4.221, 0.03, None),
    (8.497, 0.361, (1.713, 12.4)),
    (10.323, 0.188, None),
    (2.081, 0.33, (1.544, 56)),  # 10
    (1.633, 1.68, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 8.264, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.89293, -1.6796e-03, -1.8916e-04, -4.9612e-06, -2.5445e-06, 0.0, 0.0, 0.0),
    3: (0.0, 9.7431e-03, -1.747e-03, 7.5215e-04, -1.3232e-04, 9.0012e-06, 0.0, 0.0),
    4: (77.972, -3.0202e-02, 7.848e-03, -1.0553e-04, -3.0154e-04, 5.1074e-05, -2.8727e-06, 0.0),
    5: (-0.53791, -4.1094e-02, 6.3955e-03, 3.755e-04, -1.4108e-04, -8.5566e-08, -1.1579e-07, 0.0),
    6: (0.0, 2.8768e-02, -1.064e-02, 3.2593e-03, -3.4667e-04, 1.4747e-05, -7.646e-07, 0.0),
    7: (0.37993, 2.5902e-02, -7.6696e-03, 2.0284e-03, -2.6888e-04, 3.3269e-05, -2.013e-06, 0.0),
    8: (-16.399, 4.5855e-03, -1.0318e-02, 2.8962e-03, -4.8978e-04, 1.9175e-04, -4.4651e-05, 2.9714e-06),
    9: (21.37, -5.7683e-03, -1.086e-02, 4.7306e-03, -1.2326e-03, 2.6855e-04, -3.4672e-05, 9.6111e-07),
    10: (-0.17538, -9.0893e-02, 9.8031e-03, 3.0032e-04, -1.4469e-03, 5.1843e-04, -7.9969e-05, 3.985e-06),
    11: (-1.9062, -7.2459e-02, 2.5519e-02, -9.3248e-03, 2.4483e-03, -3.6467e-04, 2.2886e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12181730B2/embodiment-7")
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

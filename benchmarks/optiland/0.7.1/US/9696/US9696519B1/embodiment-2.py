"""US9696519B1/embodiment-2: wide-angle lens, 5 elements, 1.62 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.62 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.771, 0.293, (1.544, 56)),  # 1
    (13.891, 0.935, None),
    (INF, 0.025, None),  # 3: stop
    (3.274, 0.739, (1.544, 56)),
    (-1.004, 0.035, None),  # 5
    (4.001, 0.25, (1.639, 23.5)),
    (1.446, 0.306, None),
    (20.092, 0.96, (1.544, 56)),
    (-0.876, 0.275, None),
    (-28.409, 0.25, (1.66, 20.4)),  # 10
    (1.138, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-28.974, 4.226e-01, -3.7664e-01, 2.4768e-01, -8.8064e-02, 1.1863e-02, 0.0, 0.0),
    2: (-90.0, 1.1051e+00, -1.2315e+00, 2.5216e+00, -3.112e+00, 2.7825e+00, 0.0, 0.0),
    4: (20.0, -1.4398e-01, -4.5134e-01, 6.3744e-01, -4.3465e+00, 0.0, 0.0, 0.0),
    5: (-1.0267, -4.2553e-02, -1.5018e+00, 9.3643e+00, -3.1953e+01, 5.034e+01, -3.1887e+01, 0.0),
    6: (-3.231, -4.8896e-01, 4.0638e-01, 3.9971e-01, -3.1843e+00, 4.0319e+00, -1.4433e+00, 0.0),
    7: (-1.4627, -4.2775e-01, 6.605e-01, -8.236e-01, 5.9612e-01, -2.0891e-01, 2.2082e-02, 0.0),
    8: (-2.6496, 3.6771e-02, 2.364e-03, -1.5848e-02, 2.0829e-02, -1.1957e-02, 4.9734e-03, -1.0457e-03),
    9: (-0.99633, 4.8098e-01, -8.4899e-01, 1.079e+00, -8.1088e-01, 3.2182e-01, -5.0021e-02, 8.2897e-06),
    10: (-34.941, 2.5978e-02, -6.4299e-01, 8.6518e-01, -5.6759e-01, 1.7882e-01, -2.1116e-02, 0.0),
    11: (-4.2829, -2.5135e-01, 1.4552e-01, -4.9814e-02, 7.6735e-03, -1.8407e-04, -8.2045e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9696519B1/embodiment-2")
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

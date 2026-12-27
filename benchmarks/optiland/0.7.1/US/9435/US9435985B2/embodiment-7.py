"""US9435985B2/embodiment-7: wide-angle lens, 5 elements, 2.54 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.54 / 2.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.691, 0.4, (1.645, 22.5)),  # 1
    (1.262, 0.655, None),
    (INF, 0.04, None),  # 3: stop
    (4.268, 0.561, (1.535, 55.7)),
    (-1.942, 0.355, None),  # 5
    (-2.531, 0.258, (1.645, 22.5)),
    (9.769, 0.061, None),
    (-8.662, 1.049, (1.535, 55.7)),
    (-0.78, 0.284, None),
    (1.028, 0.3, (1.53, 55.8)),  # 10
    (0.519, 0.65, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.511, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.72743, 7.0325e-02, -1.4392e-01, 4.7306e-01, -7.3525e-01, 5.8819e-01, -1.9058e-01, 0.0),
    2: (-10.592, 7.0377e-01, -8.5584e-01, 1.7077e+00, -2.4752e+00, 3.374e+00, -2.5319e+00, 0.0),
    4: (-51.246, -7.1577e-02, -6.1543e-02, -1.8389e+00, 3.258e+00, -6.9553e+00, 0.0, 0.0),
    5: (5.1342, -2.6364e-01, 3.8404e-01, -2.3238e+00, 4.8876e+00, -4.5879e+00, 0.0, 0.0),
    6: (-6.078, -6.452e-01, 1.896e-01, 6.4492e-02, 2.2792e-01, -3.8081e-02, 0.0, 0.0),
    7: (-90.0, -3.6163e-01, 6.8334e-02, 3.399e-01, -3.2355e-01, 9.3255e-02, 0.0, 0.0),
    8: (-90.0, 1.335e-02, -4.2883e-01, 9.2455e-01, -1.0501e+00, 7.2307e-01, -2.9634e-01, 5.576e-02),
    9: (-2.0953, -7.8551e-02, 5.2635e-02, -3.3743e-02, 2.9426e-03, 1.7409e-02, -5.6241e-03, 0.0),
    10: (-16.391, -1.8401e-02, -2.0312e-02, 8.8543e-03, -1.091e-03, -4.004e-05, 1.9963e-05, -1.2791e-06),
    11: (-3.9902, -6.3178e-02, 1.793e-02, -4.2918e-03, 6.1881e-04, -4.3853e-05, 1.2943e-06, -1.3879e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-7")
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

"""US10073251B2/embodiment-3: miniature camera lens, 6 elements, 4.41 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.41 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.885, 0.761, (1.544, 55.9)),  # 1
    (26.37, 0.034, None),
    (316.487, 0.23, (1.66, 20.4)),
    (11.215, 0.2, None),
    (INF, 0.461, None),  # 5: stop
    (5.799, 0.245, (1.66, 20.4)),
    (4.203, 0.267, None),
    (-3.924, 0.302, (1.639, 23.5)),
    (-5.009, 0.088, None),
    (1.442, 0.321, (1.544, 55.9)),  # 10
    (1.851, 0.573, None),
    (4.384, 0.542, (1.515, 56.5)),
    (1.844, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.386, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.47444, -1.2016e-02, 3.6421e-02, -8.4664e-02, 8.6548e-02, -4.7134e-02, 9.334e-03, 0.0),
    2: (-57.676, -2.904e-01, 5.5183e-01, -5.8352e-01, 3.4764e-01, -1.1272e-01, 1.5899e-02, 0.0),
    3: (-8.7432, -3.0731e-01, 6.5169e-01, -7.2052e-01, 4.5189e-01, -1.5068e-01, 2.1963e-02, 0.0),
    4: (-13.161, -9.8478e-02, 1.9477e-01, -2.2763e-01, 1.2755e-01, -2.6565e-02, 0.0, 0.0),
    6: (11.664, -1.7574e-01, -2.3382e-02, 2.6829e-02, 2.4435e-02, 0.0, 0.0, 0.0),
    7: (2.3245, -1.1801e-01, -7.994e-02, 9.2615e-02, -8.0446e-02, 5.0805e-02, 0.0, 0.0),
    8: (-10.362, 1.772e-01, -1.9197e-01, 1.1731e-01, -1.0619e-01, 3.8757e-02, 0.0, 0.0),
    9: (-4.1494, -3.2251e-02, 1.1003e-01, -8.528e-02, -3.6002e-03, 2.0821e-02, -4.9721e-03, 0.0),
    10: (-7.8456, 3.6103e-03, -1.2189e-01, 9.4385e-02, -6.7215e-02, 2.5649e-02, -3.4205e-03, -1.6455e-05),
    11: (-1.1923, -9.2687e-02, -1.6031e-04, -1.1038e-02, 1.0638e-02, -3.4537e-03, 4.4569e-04, 0.0),
    12: (0.0, -2.6358e-01, 1.4129e-01, -4.6623e-02, 1.3389e-02, -3.2976e-03, 4.8175e-04, -2.8149e-05),
    13: (-7.8018, -1.3642e-01, 6.4517e-02, -2.4513e-02, 5.9165e-03, -7.2145e-04, 2.5779e-05, 1.0844e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073251B2/embodiment-3")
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

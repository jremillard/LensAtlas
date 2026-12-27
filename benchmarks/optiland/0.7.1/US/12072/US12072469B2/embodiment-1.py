"""US12072469B2/embodiment-1: miniature camera lens, 8 elements, 3.75 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.325, None),  # 1: stop
    (1.685, 0.546, (1.544, 55.9)),
    (18.567, 0.07, None),
    (2.923, 0.264, (1.639, 23.5)),
    (1.604, 0.253, None),  # 5
    (6.358, 0.426, (1.544, 55.9)),
    (-12.215, 0.05, None),
    (-10.576, 0.266, (1.544, 55.9)),
    (-11.174, 0.104, None),
    (-10.367, 0.251, (1.544, 55.9)),  # 10
    (-11.235, 0.173, None),
    (-2.06, 0.22, (1.639, 23.5)),
    (-2.681, 0.035, None),
    (3.461, 0.732, (1.544, 55.9)),
    (-7.055, 0.317, None),  # 15
    (11.111, 0.306, (1.535, 55.7)),
    (1.438, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17681, 6.5549e-03, -2.1368e-02, 5.4198e-02, -6.4445e-02, 4.4523e-02, -1.1704e-02, 0.0),
    3: (-12.776, -1.3129e-01, 3.6675e-01, -4.9085e-01, 3.7784e-01, -1.5437e-01, 2.4066e-02, 0.0),
    4: (-29.857, -1.6384e-01, 4.0304e-01, -5.1213e-01, 3.7035e-01, -1.5562e-01, 2.6062e-02, 0.0),
    5: (-12.709, 1.3995e-01, -2.2455e-01, 4.7697e-01, -5.4385e-01, 3.2179e-01, -6.9334e-02, 0.0),
    6: (-27.741, -9.327e-03, -4.4137e-03, 2.5916e-02, -4.1583e-02, 2.655e-02, -2.2918e-03, 0.0),
    7: (90.0, 5.8849e-04, -1.7985e-02, -4.2249e-03, -8.5112e-03, 0.0, 0.0, 0.0),
    8: (69.735, -2.0966e-02, 1.6769e-03, -7.7153e-03, -1.066e-03, 0.0, 0.0, 0.0),
    9: (83.732, -3.0502e-02, -2.9339e-02, -3.253e-03, -6.6123e-03, 1.455e-04, 0.0, 0.0),
    10: (62.105, -5.0212e-02, -4.1045e-02, -2.192e-02, 4.7669e-03, 1.0091e-06, 0.0, 0.0),
    11: (74.238, -1.4195e-01, 1.1718e-01, -1.0703e-01, -1.1645e-01, 3.1028e-01, -2.0573e-01, 4.5154e-02),
    12: (1.0353, -4.4139e-02, 2.424e-01, -4.2265e-01, 4.0198e-01, -1.723e-01, 2.4455e-02, 0.0),
    13: (-10.145, -1.6893e-01, 2.6139e-01, -3.0327e-01, 2.1787e-01, -8.0449e-02, 1.1717e-02, 0.0),
    14: (-48.924, -3.0918e-02, 3.7542e-02, -8.5743e-02, 5.2991e-02, -1.7634e-02, 2.5249e-03, 0.0),
    15: (-79.584, 4.9387e-03, 1.2692e-02, -2.6623e-02, 1.1128e-02, -1.735e-03, 8.2882e-05, 0.0),
    16: (14.669, -3.4608e-01, 1.893e-01, -5.8697e-02, 1.3504e-02, -2.274e-03, 2.3106e-04, -1.025e-05),
    17: (-3.1378, -2.4817e-01, 1.6312e-01, -7.5256e-02, 2.2753e-02, -4.1789e-03, 4.1494e-04, -1.695e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12072469B2/embodiment-1")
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

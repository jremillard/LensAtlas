"""US10571660B2/embodiment-1: wide-angle lens, 5 elements, 2.19 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.19 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (1.619, 0.38, (1.545, 56.1)),
    (15.067, -0.001, None),
    (INF, 0.181, None),
    (-4.555, 0.534, (1.544, 56)),  # 5
    (-1.219, 0.231, None),
    (-0.45, 0.3, (1.669, 19.5)),
    (-0.603, 0.03, None),
    (1.379, 0.3, (1.66, 20.4)),
    (0.603, 0.03, None),  # 10
    (0.608, 0.532, (1.544, 56)),
    (1.271, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0193, -1.0616e-01, -2.9045e-01, 8.4706e-01, -4.4226e+00, 0.0, 0.0, 0.0),
    3: (-55.328, -3.0635e-01, -8.7079e-01, 5.1068e-01, -4.7947e+00, 0.0, 0.0, 0.0),
    5: (-68.97, -5.029e-01, -2.5805e+00, 1.1665e+01, -5.6171e+01, 8.861e+01, -4.1566e+01, -4.7768e-02),
    6: (-18.357, -1.3527e+00, 2.4869e+00, -7.8283e+00, 1.3772e+01, -1.0186e+01, 2.5862e+00, 0.0),
    7: (-2.1587, -6.0083e-01, -3.8188e-01, 3.1917e+00, -2.6863e+00, 4.17e-01, 1.9772e-01, 0.0),
    8: (-2.191, -2.2544e-01, -3.0028e-01, 2.0542e+00, -2.9702e+00, 1.558e+00, 0.0, 0.0),
    9: (-2.3965, -5.6143e-01, 8.4651e-01, -1.213e+00, 1.102e+00, -6.6753e-01, 2.3568e-01, -3.2583e-02),
    10: (-5.302, -2.806e-01, 2.6643e-01, -2.4326e-01, 1.3512e-01, -4.2107e-02, 7.0179e-03, -4.9002e-04),
    11: (-4.8161, -2.0612e-01, 8.5384e-02, -3.3996e-02, 1.5832e-02, -4.6383e-03, 7.0803e-04, -4.5463e-05),
    12: (-7.7491, -3.4072e-02, -2.5672e-02, 2.2341e-02, -7.9231e-03, 1.1257e-03, -1.6041e-05, -5.6953e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571660B2/embodiment-1")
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

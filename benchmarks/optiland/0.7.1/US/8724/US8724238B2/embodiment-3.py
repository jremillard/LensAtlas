"""US8724238B2/embodiment-3: miniature camera lens, 5 elements, 3.39 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.409, 0.504, (1.544, 55.9)),  # 1
    (-23.91, 0.015, None),
    (INF, 0.05, None),  # 3: stop
    (2.237, 0.23, (1.634, 23.8)),
    (1.138, 0.374, None),  # 5
    (-6.123, 0.673, (1.544, 55.9)),
    (-0.809, 0.147, None),
    (-0.491, 0.26, (1.634, 23.8)),
    (-0.597, 0.315, None),
    (-1.183, 0.744, (1.544, 55.9)),  # 10
    (-24.271, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.16533, -1.6225e-02, 1.5377e-01, -6.0396e-01, 1.1094e+00, -8.4494e-01, 3.6392e-02, 0.0),
    2: (-1.0, -5.0857e-02, 2.6527e-01, -3.2586e-01, -4.7875e-01, 8.5272e-01, -2.9772e-01, 0.0),
    4: (1.0044, -3.2361e-01, 7.2004e-01, -1.5086e+00, 1.1561e+00, 5.9571e-01, -1.6794e+00, 0.0),
    5: (-0.61182, -2.345e-01, 5.6191e-01, -7.6391e-01, 2.9298e-01, 1.6097e+00, -2.2188e+00, 0.0),
    6: (-1.0, -9.1792e-02, -9.6092e-02, 3.1323e-01, -1.4024e-02, -9.8942e-01, 3.247e+00, -2.5869e+00),
    7: (-0.42052, 5.0616e-01, -1.8791e-01, 2.0679e-02, 3.0249e-01, -3.3886e-01, 2.0068e-01, -1.1482e-02),
    8: (-1.7326, 6.3783e-01, -6.7234e-01, 8.8279e-01, -6.9813e-01, 1.1243e-01, 1.6183e-01, -8.1035e-02),
    9: (-1.8043, 3.5682e-01, -2.6855e-01, 1.9884e-01, 5.5897e-02, -7.7366e-02, -4.4452e-02, 3.0976e-02),
    10: (-7.9823, -1.0638e-01, 1.0374e-01, -1.0587e-01, 4.8334e-02, 2.2787e-02, -3.1527e-02, 8.6619e-03),
    11: (-1.0, -3.8615e-02, 3.3452e-02, -3.192e-02, 1.1717e-02, -1.2611e-03, -3.0822e-04, 6.232e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-3")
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

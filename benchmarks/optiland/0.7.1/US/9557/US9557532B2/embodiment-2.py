"""US9557532B2/embodiment-2: miniature camera lens, 6 elements, 3.94 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.328, None),  # 1: stop
    (1.474, 0.564, (1.535, 55.7)),
    (30.585, 0.082, None),
    (-47.619, 0.24, (1.65, 21.4)),
    (4.363, 0.324, None),  # 5
    (-6.628, 0.283, (1.544, 55.9)),
    (-34.508, 0.072, None),
    (2.844, 0.274, (1.544, 55.9)),
    (11.292, 0.388, None),
    (-1.358, 0.273, (1.64, 23.3)),  # 10
    (-1.576, 0.183, None),
    (1.943, 0.8, (1.535, 55.7)),
    (1.364, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.39, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11174, 2.3343e-03, 1.5832e-02, -8.4995e-03, -3.9716e-02, 8.5618e-02, -6.0384e-02, 0.0),
    3: (-90.0, -5.2591e-02, 8.9665e-02, -8.0261e-02, 4.6299e-03, 3.6797e-02, -3.3085e-02, 0.0),
    4: (-90.0, -5.6655e-02, 1.0678e-01, 1.9565e-02, -9.9791e-02, 3.9348e-02, 1.5085e-02, 0.0),
    5: (2.4408, -5.6231e-03, 1.7869e-02, 1.6787e-01, -2.1187e-01, 1.6146e-01, -1.4103e-02, 0.0),
    6: (1.0, -7.9029e-02, -8.1582e-02, 5.9892e-03, 7.8534e-02, 9.4139e-03, 0.0, 0.0),
    7: (1.0, -1.8176e-01, -2.0343e-02, 2.0276e-02, -1.0907e-02, 5.664e-03, 0.0, 0.0),
    8: (-19.808, -6.8228e-02, -1.4521e-02, -4.4084e-02, -5.0412e-02, 2.4422e-02, 6.8879e-02, -6.7805e-02),
    9: (20.0, 1.5838e-03, -5.217e-02, 5.1846e-04, 1.2389e-02, -7.0685e-03, 2.0672e-03, 0.0),
    10: (-9.8704, -5.8078e-02, -3.2395e-02, 9.8373e-02, -4.5656e-02, 5.4894e-03, 1.8649e-03, -1.9111e-03),
    11: (-0.48227, 8.1628e-02, -4.2407e-02, 3.3761e-02, 9.8164e-03, -5.4144e-03, -4.0957e-03, 1.4265e-03),
    12: (-20.081, -1.7284e-01, 9.4319e-02, -6.5496e-02, 3.8568e-02, -1.2241e-02, 1.9015e-03, -1.1537e-04),
    13: (-6.8425, -7.5084e-02, 3.1007e-02, -1.4033e-02, 4.4694e-03, -9.0502e-04, 1.0231e-04, -4.8045e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557532B2/embodiment-2")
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

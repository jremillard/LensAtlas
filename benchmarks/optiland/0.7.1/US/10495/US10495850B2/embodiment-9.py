"""US10495850B2/embodiment-9: miniature camera lens, 6 elements, 5.57 mm, f/2.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.57 / 2.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.096, 2.135, (1.566, 37.4)),  # 1
    (3.78, 3.468, None),
    (4.162, 2.4, (1.544, 56)),
    (-15.711, 0.399, None),
    (INF, 0.262, None),  # 5: stop
    (12.01, 0.4, (1.614, 26)),
    (2.839, 0.134, None),
    (4.702, 1.399, (1.544, 56)),
    (-5.177, 0.555, None),
    (2.071, 0.571, (1.544, 56)),  # 10
    (2.215, 1.385, None),
    (6.779, 0.46, (1.566, 37.4)),
    (2.474, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.488, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.06168, -2.1279e-04, -1.9893e-05, 5.3731e-07, 0.0, 0.0, 0.0, 0.0),
    2: (0.0019913, -1.0463e-03, -1.2084e-04, 1.5724e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-0.64898, -9.4963e-04, -1.7063e-04, 7.1077e-06, 0.0, 0.0, 0.0, 0.0),
    4: (12.911, -2.9219e-03, 4.605e-05, 1.7593e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-16.825, -4.7132e-02, 1.0084e-02, -1.8624e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-0.83121, -4.6005e-02, 1.3027e-02, -4.7053e-03, 1.456e-03, -2.2069e-04, 0.0, 0.0),
    8: (-26.707, 2.5764e-02, -1.2785e-02, 2.9079e-03, -1.386e-04, -1.5448e-05, 0.0, 0.0),
    9: (2.4372, -3.6315e-02, 1.6501e-02, -6.7819e-03, 2.0158e-03, -3.7894e-04, 3.7185e-05, 0.0),
    10: (-4.7084, 1.1753e-02, -7.9879e-03, 8.3862e-04, -1.2416e-04, 2.5668e-06, 1.5616e-06, 0.0),
    11: (-1.2763, -5.0809e-03, -4.5673e-04, -1.3838e-03, 4.9883e-04, -7.4096e-05, 5.3822e-06, -1.6011e-07),
    12: (-0.19422, -1.0371e-01, 3.3005e-02, -8.696e-03, 2.0369e-03, -3.0677e-04, 2.4498e-05, -7.9467e-07),
    13: (-9.0369, -4.7122e-02, 1.285e-02, -2.7804e-03, 4.4328e-04, -4.5824e-05, 2.6997e-06, -6.8478e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10495850B2/embodiment-9")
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

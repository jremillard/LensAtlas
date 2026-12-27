"""US9696519B1/embodiment-3: wide-angle lens, 5 elements, 1.53 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.53 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.154, 0.355, (1.535, 55.8)),  # 1
    (6.814, 0.967, None),
    (INF, 0.025, None),  # 3: stop
    (3.138, 0.626, (1.544, 56)),
    (-1.043, 0.035, None),  # 5
    (-3.893, 0.25, (1.535, 55.8)),
    (2.144, 0.142, None),
    (2.656, 0.997, (1.535, 55.8)),
    (-0.795, 0.035, None),
    (1.977, 0.283, (1.66, 20.4)),  # 10
    (0.647, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.643, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-28.974, 2.9643e-01, -2.1472e-01, 1.088e-01, -2.8884e-02, 2.8959e-03, 0.0, 0.0),
    2: (-90.0, 7.6545e-01, -6.1991e-01, 1.1538e+00, -1.4394e+00, 1.2542e+00, 0.0, 0.0),
    4: (20.0, -2.7076e-01, -3.099e-01, 6.604e-01, -6.835e+00, 0.0, 0.0, 0.0),
    5: (-1.1003, -4.2096e-01, -1.6826e-01, 1.3207e+01, -6.2038e+01, 1.1287e+02, -8.0175e+01, 0.0),
    6: (-3.231, -1.2722e+00, 5.4884e+00, -1.0259e+01, 8.8313e+00, -3.3043e+00, 4.0348e-01, 0.0),
    7: (-0.19457, -7.8879e-01, 1.5941e+00, -1.6685e+00, 1.0163e+00, -4.0366e-01, 7.6169e-02, 0.0),
    8: (-2.6496, -4.2643e-02, -6.2078e-02, 4.4639e-02, 1.5325e-02, -1.595e-02, 4.2082e-03, -4.557e-04),
    9: (-0.93538, 8.8807e-01, -2.2363e+00, 3.6782e+00, -3.5168e+00, 1.7078e+00, -3.191e-01, 8.089e-04),
    10: (-34.941, -1.0295e-01, -1.3177e+00, 2.3456e+00, -2.1004e+00, 9.328e-01, -1.5584e-01, 0.0),
    11: (-4.2829, -3.7312e-01, 2.576e-01, -1.0807e-01, 8.743e-03, 1.3967e-02, -6.1205e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9696519B1/embodiment-3")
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

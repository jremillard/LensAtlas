"""US9857563B2/embodiment-6: miniature camera lens, 6 elements, 6.54 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.54 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.629, None),  # 1
    (1.617, 1.225, (1.544, 55.9)),
    (-9.634, 0.04, None),
    (16.482, 0.23, (1.66, 20.4)),
    (3.33, 0.296, None),  # 5: stop
    (-10.149, 0.23, (1.639, 23.3)),
    (4.996, 0.408, None),
    (-53.076, 0.385, (1.66, 20.4)),
    (-4.283, 0.04, None),
    (-5.481, 0.24, (1.544, 55.9)),  # 10
    (10.328, 1.295, None),
    (-5.186, 0.727, (1.544, 55.9)),
    (-11.435, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.311, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.14143, 8.6448e-06, 3.6125e-03, -8.1227e-03, 5.9389e-03, -2.5663e-03, 0.0, 0.0),
    3: (47.747, 3.0752e-02, -4.1492e-02, 4.176e-02, -2.2397e-02, 5.058e-03, 0.0, 0.0),
    4: (-90.0, -2.325e-02, 8.2028e-02, -4.0305e-02, 2.8482e-02, -1.3852e-02, 5.0425e-03, 0.0),
    5: (6.3794, -1.1041e-01, 3.8356e-01, -7.1609e-01, 1.4956e+00, -1.649e+00, 8.2596e-01, 0.0),
    6: (-90.0, -2.128e-01, 7.266e-01, -8.9918e-01, 7.1062e-01, -3.0659e-01, 8.5038e-02, -6.7921e-03),
    7: (-4.441, -2.0796e-01, 7.2163e-01, -9.6176e-01, 7.249e-01, -2.3745e-01, 0.0, 0.0),
    8: (90.0, -1.9638e-01, 1.369e-01, -1.5208e-01, -4.9744e-02, 1.2212e-01, 0.0, 0.0),
    9: (-88.802, -4.5226e-01, 9.1611e-01, -1.3563e+00, 7.5505e-01, 4.1733e-01, -7.3178e-01, 2.6928e-01),
    10: (22.544, -3.4703e-01, 9.1005e-01, -1.2642e+00, 5.887e-01, 5.9167e-01, -8.3419e-01, 2.8577e-01),
    11: (-13.395, -8.0218e-02, 1.6768e-01, -2.16e-01, 2.1216e-01, -1.4676e-01, 5.678e-02, -8.9511e-03),
    12: (-90.0, -9.7259e-02, 6.7701e-02, -3.4474e-02, 1.411e-02, -3.6534e-03, 5.0276e-04, -2.7796e-05),
    13: (-35.331, -4.8007e-02, -2.8337e-03, 1.235e-02, -7.3732e-03, 2.2076e-03, -3.3314e-04, 2.0058e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857563B2/embodiment-6")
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

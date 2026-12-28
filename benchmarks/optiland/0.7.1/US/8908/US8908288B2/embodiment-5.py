"""US8908288B2/embodiment-5: miniature camera lens, 5 elements, 1.58 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.58 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.657, 0.305, (1.634, 23.8)),  # 1
    (1.826, 0.169, None),
    (INF, -0.014, None),  # 3: stop
    (2.888, 0.369, (1.544, 55.9)),
    (-2.246, 0.081, None),  # 5
    (-2.35, 0.25, (1.634, 23.8)),
    (4.534, 0.071, None),
    (-2.473, 0.522, (1.544, 55.9)),
    (-0.509, 0.03, None),
    (0.944, 0.334, (1.544, 55.9)),  # 10
    (0.452, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.069, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.36291, 3.7017e-01, 4.6951e-01, -3.0455e+00, 1.3208e+01, -1.8504e+01, 0.0, 0.0),
    2: (-4.6181, 1.2741e+00, -3.8138e+00, 3.8161e+01, -1.1864e+02, 4.0189e+00, 0.0, 0.0),
    4: (-11.144, 2.9495e-01, -1.8373e+00, 1.2404e+01, -1.4936e+02, 0.0, 0.0, 0.0),
    5: (-15.447, -1.7894e+00, 1.3354e-02, -7.0453e+00, -8.3306e-01, 0.0, 0.0, 0.0),
    6: (-45.854, -3.1722e+00, 4.4804e+00, -3.6627e+01, 1.992e+02, -2.4787e+02, 0.0, 0.0),
    7: (-77.711, -1.0036e+00, 2.2964e+00, -4.3515e+00, 0.0, 0.0, 0.0, 0.0),
    8: (12.977, 5.9064e-01, -2.7316e+00, 1.5623e+01, -5.4635e+01, 1.0813e+02, -1.2243e+02, 6.1883e+01),
    9: (-1.7868, -4.1718e-01, -2.2298e-01, 2.569e+00, -4.6955e+00, 4.7456e+00, 1.5991e+01, -2.3784e+01),
    10: (-2.0138, -1.4541e+00, 2.5811e+00, -3.6644e+00, 3.6599e+00, -2.2811e+00, 8.3262e-01, -1.4041e-01),
    11: (-3.3898, -8.1809e-01, 1.4514e+00, -2.0519e+00, 1.8839e+00, -1.0285e+00, 2.9749e-01, -3.4701e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-5")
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

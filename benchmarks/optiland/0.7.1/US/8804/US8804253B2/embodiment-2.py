"""US8804253B2/embodiment-2: miniature camera lens, 5 elements, 3.77 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.77 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.69157, 0.449, (1.544, 55.9)),  # 1
    (-15.704, -0.041, None),
    (INF, 0.091, None),  # 3: stop
    (-6.4463, 0.265, (1.607, 26.6)),
    (3.9978, 0.161, None),  # 5
    (1.33266, 0.279, (1.544, 55.9)),
    (1.56343, 0.616, None),
    (9.6376, 0.429, (1.544, 55.9)),
    (-11.9732, 0.549, None),
    (2.70568, 0.603, (1.544, 55.9)),  # 10
    (1.45969, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.09185, -1.32003e-02, -5.72652e-02, -2.822e-01, 2.24837e-01, -2.15313e-01, 1.9433e-01),
    2: (-1.0, -2.18025e-01, -6.64144e-02, 6.65974e-01, -1.1585e+00, 6.98436e-01, -5.12475e-06),
    4: (-3.0377, 1.3115e-01, -6.6709e-02, 3.92497e-01, -2.26475e-01, 1.35838e-02, 0.0),
    5: (-14.9912, 2.33486e-01, -1.05388e-02, -1.32784e-01, 1.30429e-01, 6.09018e-02, 0.0),
    6: (-1.0, -1.28268e-01, 1.41129e-01, -1.2368e-01, 3.91273e-02, 3.83758e-03, 0.0),
    7: (-2.28878, -4.01644e-02, 5.21506e-02, -3.09398e-02, -9.77103e-03, 2.9153e-03, 5.90981e-03),
    8: (-1.0, -3.20094e-02, 1.87395e-02, -1.33942e-01, 1.10591e-01, -2.29721e-02, -1.13837e-02),
    9: (10.0, -4.18269e-02, 1.13696e-02, -3.20276e-02, 1.62153e-02, 1.47472e-03, -1.56983e-03),
    10: (-1.0, -2.14203e-01, 3.26143e-03, 2.29132e-02, -3.61726e-03, -2.12319e-04, 3.45652e-05),
    11: (-1.0, -2.01317e-01, 5.69734e-02, -1.54767e-02, 3.16374e-03, -4.28025e-04, 2.6894e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8804253B2/embodiment-2")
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

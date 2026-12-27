"""US11194126B2/embodiment-10: wide-angle lens, 5 elements, 1.63 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.63 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.054, None),  # 1: stop
    (100.0, 0.46, (1.634, 20.4)),
    (-1.453, 0.116, None),
    (-4.75, 0.2, (1.634, 20.4)),
    (-6.579, -0.3, None),  # 5
    (INF, 0.551, None),
    (-0.457, 0.391, (1.634, 20.4)),
    (-0.618, 0.02, None),
    (2.689, 1.246, (1.535, 56)),
    (-0.597, 0.02, None),  # 10
    (-6.624, 0.2, (1.617, 23.5)),
    (0.81, 0.744, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-99.0, -4.876e-01, 5.1838e+00, -5.6953e+01, 2.2889e+02, -1.9035e+02, -7.8781e+02, 0.0),
    3: (0.30931, -4.9878e-01, -4.0271e+00, 3.7908e+01, -1.9718e+02, 5.0104e+02, -5.1953e+02, 0.0),
    4: (39.799, -8.2035e-01, -2.81e+00, 9.1139e+00, -3.4928e+01, 4.0098e+01, 0.0, 0.0),
    5: (54.395, -3.1468e-01, 3.8839e-01, -5.7184e+00, 1.1659e+01, -7.507e+00, 0.0, 0.0),
    7: (-2.8715, -1.923e+00, 1.2498e+01, -4.9572e+01, 1.1216e+02, -1.2799e+02, 5.6616e+01, 0.0),
    8: (-3.1914, -8.7783e-01, 3.5519e+00, -1.0085e+01, 1.6388e+01, -1.3103e+01, 3.9913e+00, 0.0),
    9: (0.90092, -2.1859e-02, -3.183e-01, 4.3197e-01, -2.6829e-01, 7.7567e-02, -7.4802e-03, 0.0),
    10: (-3.2861, -2.7462e-01, 5.0306e-01, -6.6048e-01, 5.07e-01, -2.0254e-01, 3.5924e-02, -1.1242e-03),
    11: (-0.091177, -1.8549e-01, 2.4512e-01, -1.3311e-01, 4.3456e-02, -9.0792e-03, 1.112e-03, -5.7144e-05),
    12: (-3.1556, -4.4475e-01, 5.0764e-01, -3.8087e-01, 1.7646e-01, -4.7978e-02, 6.9142e-03, -4.011e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194126B2/embodiment-10")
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

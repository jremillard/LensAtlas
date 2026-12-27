"""US9557530B2/embodiment-4: miniature camera lens, 6 elements, 3.53 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.254, None),  # 1: stop
    (1.599, 0.365, (1.56, 57.5)),
    (1.844, 0.054, None),
    (1.515, 0.297, (1.56, 57.5)),
    (2.648, 0.166, None),  # 5
    (3.036, 0.2, (1.639, 23.5)),
    (2.175, 0.238, None),
    (29.996, 0.505, (1.56, 57.5)),
    (-2.077, 0.235, None),
    (-0.835, 0.331, (1.65, 21.5)),  # 10
    (-1.297, 0.045, None),
    (2.174, 1.3, (1.535, 55.7)),
    (1.871, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.417, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.33936, -1.1852e-02, 4.9655e-02, -1.374e-01, 2.3744e-01, -2.0792e-01, 8.8034e-02, 0.0),
    3: (-9.6136, -5.9185e-03, -2.6623e-02, -2.1649e-01, 5.1951e-01, -2.638e-01, -4.2912e-03, 0.0),
    4: (-4.9363, -2.6788e-02, -4.0969e-02, -2.8445e-01, 2.6852e-01, 5.3902e-01, -5.5925e-01, 0.0),
    5: (6.1135, -1.0288e-01, -6.5521e-02, -3.6841e-01, 3.3276e-01, 5.2193e-01, -6.3457e-01, 0.0),
    6: (4.916, -2.4599e-01, 1.1104e-01, -6.8215e-01, 1.1415e+00, -7.408e-01, 1.3559e-01, 0.0),
    7: (-11.171, -3.1379e-02, 1.1201e-01, -6.0872e-01, 1.3719e+00, -1.355e+00, 5.0344e-01, 0.0),
    8: (-10.006, -4.7421e-02, -7.9729e-02, 4.4855e-01, -1.0172e+00, 1.3776e+00, -9.5887e-01, 2.5678e-01),
    9: (-16.3, -2.2405e-01, 1.0426e-01, -5.9253e-02, 1.1709e-01, -2.8073e-02, -1.0998e-02, 0.0),
    10: (-6.3675, -3.4712e-01, 7.6959e-01, -1.4811e+00, 2.1568e+00, -1.755e+00, 7.2638e-01, -1.2146e-01),
    11: (-13.594, -4.6838e-01, 8.3997e-01, -1.0218e+00, 8.5166e-01, -4.0679e-01, 9.9283e-02, -9.6821e-03),
    12: (-0.39202, -4.6666e-01, 4.6148e-01, -4.0382e-01, 2.3655e-01, -7.9215e-02, 1.3811e-02, -9.7899e-04),
    13: (-4.562, -7.8668e-02, 3.4434e-02, -1.1789e-02, 2.4473e-03, -2.9729e-04, 1.8785e-05, -4.4707e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-4")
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

"""US11662551B2/embodiment-13: miniature camera lens, 4 elements, 2.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.077, None),  # 1: stop
    (2.885, 0.941, (1.639, 23.5)),
    (6.592, 0.227, None),
    (1.11, 0.24, (1.639, 23.5)),
    (1.391, 0.149, None),  # 5
    (INF, 0.292, None),
    (-1.641, 0.594, (1.639, 23.5)),
    (-0.96, 0.025, None),
    (1.171, 0.421, (1.639, 23.5)),
    (0.768, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-91.0, 4.4267e-01, -2.1593e+00, 7.7369e+00, -1.8121e+01, 2.5214e+01, -1.8869e+01, 5.8258e+00, 0.0, 0.0),
    3: (-1.0, -2.9181e-01, 1.8166e-03, 6.181e-01, -1.5611e+00, 1.9832e+00, -1.3104e+00, 3.6346e-01, 0.0, 0.0),
    4: (-1.0, -2.9253e-01, 3.4066e-01, -6.7219e+00, 2.6023e+01, -6.1569e+01, 9.1688e+01, -8.1397e+01, 3.9135e+01, -7.8492e+00),
    5: (-1.0, 2.1555e-01, -8.007e-01, -1.3542e+00, 6.1767e+00, -9.6871e+00, 8.4526e+00, -4.4194e+00, 1.3081e+00, -1.6782e-01),
    7: (-3.2569, 2.7742e-01, -8.4258e-02, -1.0119e+00, 4.3433e+00, -7.7697e+00, 7.384e+00, -3.8263e+00, 9.6695e-01, -8.0741e-02),
    8: (-2.0, 2.5187e-01, -6.1894e-01, 7.835e-01, 9.0423e-01, -4.7763e+00, 7.4693e+00, -5.756e+00, 2.195e+00, -3.3027e-01),
    9: (-1.95685, -2.9633e-01, -1.9506e-01, 7.9593e-01, -1.1966e+00, 1.0567e+00, -5.7315e-01, 1.8534e-01, -3.2375e-02, 2.3224e-03),
    10: (-2.0, -7.3286e-01, 8.4e-01, -8.8777e-01, 7.0844e-01, -3.9903e-01, 1.5156e-01, -3.6716e-02, 5.1003e-03, -3.0762e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662551B2/embodiment-13")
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

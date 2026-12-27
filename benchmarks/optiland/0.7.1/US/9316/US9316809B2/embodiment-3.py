"""US9316809B2/embodiment-3: miniature camera lens, 4 elements, 1.97 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.97 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.159, None),  # 1: stop
    (0.749, 0.407, (1.544, 55.9)),
    (2.126, 0.154, None),
    (-2.745, 0.2, (1.64, 23.3)),
    (-2.764, 0.279, None),  # 5
    (-2.297, 0.2, (1.64, 23.3)),
    (200.0, 0.03, None),
    (0.627, 0.324, (1.544, 55.9)),
    (0.653, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.208, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1604, 2.0512e-01, 3.1554e+00, -3.475e+01, 2.0912e+02, -6.1663e+02, 6.6593e+02, 0.0),
    3: (-88.051, 1.1127e+00, -1.6458e+01, 1.6145e+02, -1.1983e+03, 4.554e+03, -6.9693e+03, 0.0),
    4: (-12.113, -5.2386e-01, -1.2974e+01, 1.6586e+02, -1.4235e+03, 6.3032e+03, -1.0416e+04, 0.0),
    5: (-19.752, -1.0364e-01, -9.0172e+00, 8.2146e+01, -4.1782e+02, 1.2232e+03, -1.0666e+03, 0.0),
    6: (-90.0, 2.064e+00, -2.2975e+01, 1.6858e+02, -9.4157e+02, 3.1679e+03, -5.8363e+03, 4.437e+03),
    7: (-1.0, -8.5491e-01, 1.0362e+01, -5.7626e+01, 1.6212e+02, -2.6463e+02, 2.3707e+02, -8.9033e+01),
    8: (-8.8175, -2.0545e+00, 5.0252e+00, -9.0422e+00, 1.2686e+01, -1.1561e+01, 5.8056e+00, -1.2132e+00),
    9: (-1.6809, -2.415e+00, 6.1339e+00, -1.1769e+01, 1.4806e+01, -1.1158e+01, 4.5205e+00, -7.5262e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-3")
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

"""US10338355B2/embodiment-4: miniature camera lens, 5 elements, 2.62 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.62 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.059, None),  # 1: stop
    (2.145, 0.35, (1.566, 30.2)),
    (2.488, 0.052, None),
    (1.602, 0.54, (1.535, 55.9)),
    (-4.082, 0.05, None),  # 5
    (-2.073, 0.25, (1.634, 20.4)),
    (-16.648, 0.301, None),
    (-2.844, 0.656, (1.634, 20.4)),
    (-0.517, 0.05, None),
    (-4.084, 0.35, (1.634, 20.4)),  # 10
    (0.649, 0.6, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.9414, -8.5151e-02, 1.4136e-01, -1.1954e+00, 2.4707e+00, -2.8733e+00),
    3: (-9.3083, -5.7236e-01, 1.7374e-01, -9.5315e-01, 1.6184e+00, -5.3888e-01),
    4: (-9.8877, -2.8569e-01, -1.5508e-01, -1.4912e+00, 2.9476e+00, -1.032e+00),
    5: (-49.666, -3.5211e-01, -8.6494e-02, -1.4312e-01, -3.7743e-01, 5.6513e-01),
    6: (2.4288, -2.1979e-01, 3.6141e-01, 3.5162e-01, -2.1277e+00, 1.6155e+00),
    7: (10.0, -2.0408e-02, 2.1386e-01, -1.4433e-01, -2.5172e-01, 1.3961e-01),
    8: (5.5234, -2.2133e-01, 1.0267e+00, -2.6766e+00, 2.8226e+00, -9.8858e-01),
    9: (-4.4636, -5.8476e-01, 1.6874e+00, -2.8432e+00, 2.1029e+00, -5.0741e-01),
    10: (5.7857, 2.6343e-01, -2.8908e-01, -2.4869e-01, 4.1155e-01, -1.4309e-01),
    11: (-9.2412, -3.3472e-02, -6.226e-02, 3.1237e-02, -5.1285e-03, -1.0295e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10338355B2/embodiment-4")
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

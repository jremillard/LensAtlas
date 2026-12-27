"""US9001435B2/embodiment-4: miniature camera lens, 5 elements, 3.92 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.92 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.354, None),  # 1: stop
    (1.393, 0.574, (1.556, 55.9)),
    (321.703, 0.045, None),
    (-128.604, 0.23, (1.634, 23.8)),
    (3.547, 0.468, None),  # 5
    (-5.332, 0.329, (1.634, 23.8)),
    (-5.678, 0.471, None),
    (14.868, 0.26, (1.634, 23.8)),
    (5.2, 0.141, None),
    (2.137, 1.04, (1.556, 55.9)),  # 10
    (1.781, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.197, -2.3246e-02, 1.2137e-01, -3.6172e-01, 5.4659e-01, -3.9891e-01, 8.9051e-02, 0.0),
    3: (-1.0, 1.7994e-02, -2.6445e-01, 1.1647e+00, -2.26e+00, 2.009e+00, -6.6266e-01, 0.0),
    4: (5.0, -2.6907e-02, -6.2364e-02, 7.7351e-01, -1.8364e+00, 1.8783e+00, -6.4958e-01, 0.0),
    5: (-5.1609, -4.4871e-03, 1.029e-01, -4.3482e-02, 4.8845e-02, -1.9781e-01, 3.8757e-01, 0.0),
    6: (-26.501, -1.6675e-01, -2.9804e-01, -1.3662e-01, 3.1758e+00, -8.7042e+00, 1.0106e+01, -4.1666e+00),
    7: (-10.431, -1.1719e-01, -5.6586e-02, -8.5469e-01, 3.0549e+00, -4.5312e+00, 3.2958e+00, -9.1176e-01),
    8: (-0.99994, 3.7309e-01, -7.99e-01, 8.3584e-01, -6.2887e-01, 2.6887e-01, -5.457e-02, 3.6907e-03),
    9: (-25.253, 1.5589e-01, -2.4427e-01, 1.3546e-01, -5.9006e-02, 2.0687e-02, -4.1561e-03, 3.2418e-04),
    10: (-2.4136, -3.7668e-01, 2.5482e-01, -1.0146e-01, 2.6058e-02, -4.1768e-03, 3.768e-04, -1.456e-05),
    11: (-2.8276, -1.9313e-01, 1.1174e-01, -5.4508e-02, 1.757e-02, -3.3654e-03, 3.4198e-04, -1.4104e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-4")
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

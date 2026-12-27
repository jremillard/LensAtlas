"""US9964737B2/embodiment-7: miniature camera lens, 6 elements, 4.711 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.711 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.122, None),  # 1: stop
    (3.689967156, 0.619, (1.544, 55.96)),
    (10.15051673, 0.0, None),
    (INF, 0.308, None),
    (4.932154633, 0.4, (1.642, 22.46)),  # 5
    (2.797467649, 0.23, None),
    (4.674874411, 0.836, (1.544, 55.96)),
    (-7.478400266, 0.548, None),
    (-1.757075359, 0.897, (1.544, 55.96)),
    (-1.134088735, 0.05, None),  # 10
    (96.86973929, 0.561, (1.642, 22.46)),
    (-5.88113609, 0.05, None),
    (4.231544282, 0.467, (1.642, 22.46)),
    (1.146409695, 0.643, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 1.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-33.79632, 7.993994e-02, -5.724971e-02, -1.51844e-01, 6.856154e-01, -1.223256e+00, 1.151111e+00, -5.606967e-01, 1.112092e-01),
    3: (-89.98194, -4.047801e-02, 3.613439e-02, -8.313819e-02, 9.463156e-02, -7.111641e-02, 2.874412e-02, -5.027443e-03, 0.0),
    5: (-58.78008, -6.418745e-02, 5.572651e-03, -5.048433e-02, 8.171308e-02, -7.435358e-02, 3.213441e-02, -5.466707e-03, 0.0),
    6: (-24.63364, 5.046145e-03, -7.46946e-02, 7.786042e-02, -5.199731e-02, 1.885257e-02, -3.477134e-03, 2.819103e-04, 0.0),
    7: (-2.16601, -4.763981e-02, 3.941855e-02, -4.772409e-02, 3.810534e-02, -1.835547e-02, 4.368274e-03, -3.81604e-04, 0.0),
    8: (-68.51399, -6.132121e-02, 3.915203e-02, -3.10421e-02, 1.580021e-02, -4.127622e-03, 4.437079e-04, -4.593235e-06, 0.0),
    9: (-0.7582192, -6.210813e-02, 9.76069e-02, -8.334447e-02, 4.249573e-02, -1.239566e-02, 1.996034e-03, -1.365572e-04, 0.0),
    10: (-2.583036, -5.368869e-02, 4.590223e-02, -3.498679e-02, 1.456705e-02, -3.174696e-03, 3.102134e-04, -5.82491e-06, 0.0),
    11: (16.82817, 1.436503e-02, 1.381287e-02, -1.496343e-02, 5.74793e-03, -1.291033e-03, 1.560978e-04, -7.534341e-06, 0.0),
    12: (1.415192, -2.228284e-03, 3.719581e-02, -1.642807e-02, 3.361391e-03, -3.777368e-04, 2.291097e-05, -5.923138e-07, 0.0),
    13: (-90.0, -3.286713e-02, 1.913133e-02, -4.962593e-03, 7.71475e-04, -7.708023e-05, 4.609233e-06, -1.24557e-07, 0.0),
    14: (-4.843079, -3.645622e-02, 1.312376e-02, -3.457824e-03, 5.793743e-04, -5.791376e-05, 3.132798e-06, -7.07641e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9964737B2/embodiment-7")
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

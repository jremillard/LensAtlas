"""US10852513B2/embodiment-1: miniature camera lens, 7 elements, 4.3 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.632, None),  # 1: stop
    (1.985, 0.835, (1.545, 56.1)),
    (9.837, 0.066, None),
    (4.076, 0.18, (1.669, 19.5)),
    (2.633, 0.278, None),  # 5
    (INF, 0.109, None),
    (55.793, 0.374, (1.544, 56)),
    (-17.254, 0.275, None),
    (11.561, 0.24, (1.669, 19.5)),
    (6.889, 0.457, None),  # 10
    (15.018, 1.071, (1.544, 56)),
    (-1.706, 0.539, None),
    (-3.519, 0.25, (1.544, 56)),
    (2.783, 0.142, None),
    (-6.694, 0.26, (1.544, 56)),  # 15
    (-99.785, 0.208, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.208, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.93218, 1.6901e-02, 6.0885e-03, -2.9226e-03, 2.0802e-03, -4.3651e-04, 0.0, 0.0, 0.0, 0.0),
    3: (44.987, -5.8882e-02, 9.1523e-02, -8.218e-02, 3.7155e-02, -7.0292e-03, 0.0, 0.0, 0.0, 0.0),
    4: (4.2613, -1.385e-01, 1.7652e-01, -1.4674e-01, 6.8142e-02, -1.2451e-02, 0.0, 0.0, 0.0, 0.0),
    5: (0.32516, -8.6356e-02, 9.8411e-02, -5.56e-02, 1.2391e-02, 3.8958e-03, 0.0, 0.0, 0.0, 0.0),
    7: (90.0, -3.6472e-02, -8.881e-03, 1.0449e-02, -2.0478e-02, 7.756e-03, 0.0, 0.0, 0.0, 0.0),
    8: (-99.0, -8.6631e-02, 8.9209e-02, -1.7657e-01, 2.1393e-01, -1.6631e-01, 7.0137e-02, -1.2165e-02, 0.0, 0.0),
    9: (3.1207, -2.1782e-01, 1.5355e-01, -2.0585e-01, 2.1111e-01, -1.3933e-01, 4.7123e-02, -5.9268e-03, 0.0, 0.0),
    10: (9.1149, -1.8712e-01, 9.8817e-02, -8.034e-02, 5.1194e-02, -2.0396e-02, 3.5442e-03, 0.0, 0.0, 0.0),
    11: (17.836, -1.7613e-02, -1.772e-02, 1.661e-02, -1.4044e-02, 6.6455e-03, -1.6462e-03, 1.6128e-04, 0.0, 0.0),
    12: (-9.6798, -1.0984e-01, 1.0441e-01, -8.0119e-02, 3.9062e-02, -1.2214e-02, 2.3582e-03, -2.5061e-04, 1.1043e-05, 0.0),
    13: (-0.01827, -5.5684e-02, 8.8187e-03, 1.297e-03, -5.8907e-04, 1.2397e-04, -1.7584e-05, 1.5239e-06, -7.026e-08, 1.3093e-09),
    14: (-8.587, -1.5307e-01, 8.3107e-02, -2.7748e-02, 5.8788e-03, -8.1295e-04, 7.2678e-05, -4.0785e-06, 1.3449e-07, -2.0734e-09),
    15: (-23.146, 1.0595e-02, -5.3967e-03, 1.3939e-03, -1.9527e-04, 1.5272e-05, -6.2167e-07, 1.0196e-08, 0.0, 0.0),
    16: (-0.35495, 7.2566e-02, -4.292e-02, 1.3009e-02, -2.4397e-03, 2.9795e-04, -2.3674e-05, 1.1754e-06, -3.2999e-08, 3.9854e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852513B2/embodiment-1")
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

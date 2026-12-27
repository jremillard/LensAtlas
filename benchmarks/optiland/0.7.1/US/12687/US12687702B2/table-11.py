"""US12687702B2/table-11: miniature camera lens, 7 elements, 2.916 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.916 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -12.861, None),  # 1: stop
    (18.14, 1.545, (1.7725, 49.61)),
    (4.664, 2.296, None),
    (40.294, 0.713, (1.5365, 55.98)),
    (4.48, 2.202, None),  # 5
    (-21.772, 4.972, (1.6604, 20.53)),
    (-7.915, 1.061, None),
    (13.11, 1.734, (1.497, 81.59)),
    (-5.729, 0.177, None),
    (16.646, 2.316, (1.5365, 55.98)),  # 10
    (-7.617, 0.0, None),
    (-7.617, 0.777, (1.6604, 20.53)),
    (5.326, 0.862, None),
    (4.822, 3.618, (1.5365, 55.98)),
    (-14.113, 0.359, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 2.832, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (69.587, 5.5075e-03, -7.7786e-04, 1.1346e-04, -1.2665e-05, 9.7843e-07, -5.0305e-08, 1.6452e-09, -3.1071e-11, 2.6863e-13),
    5: (0.477, 6.4604e-03, 2.3257e-04, -6.7096e-04, 3.3178e-04, -8.742e-05, 1.3819e-05, -1.3135e-06, 6.9229e-08, -1.5634e-09),
    6: (36.729, -1.8252e-03, -5.8479e-04, 2.7868e-04, -9.3369e-05, 1.8444e-05, -2.2272e-06, 1.5576e-07, -5.452e-09, 6.797e-11),
    7: (-12.349, -4.7317e-03, 3.474e-04, 3.1195e-05, -3.4952e-05, 1.2529e-05, -2.5472e-06, 3.0147e-07, -1.9266e-08, 5.2017e-10),
    10: (-96.435, -1.6126e-03, 2.9507e-04, -4.0637e-04, 2.1814e-04, -6.7502e-05, 1.2813e-05, -1.4642e-06, 9.24e-08, -2.4694e-09),
    11: (-31.845, -1.4734e-02, 4.0625e-03, -4.9221e-04, -2.0008e-04, 9.008e-05, -1.7209e-05, 1.8146e-06, -1.02e-07, 2.3514e-09),
    12: (-31.845, -1.4734e-02, 4.0625e-03, -4.9221e-04, -2.0008e-04, 9.008e-05, -1.7209e-05, 1.8146e-06, -1.02e-07, 2.3514e-09),
    13: (-6.888, -5.7877e-03, 2.1055e-03, -5.9139e-04, 1.0582e-04, -1.3012e-05, 1.0689e-06, -5.5038e-08, 1.6206e-09, -2.2772e-11),
    14: (-3.2344, -4.5682e-03, 1.2707e-03, -2.3757e-04, 3.3366e-05, -3.4413e-06, 2.4782e-07, -1.1744e-08, 3.2449e-10, -3.8463e-12),
    15: (-178.77, -6.4457e-03, 1.6399e-03, -3.0033e-04, 4.2229e-05, -4.1116e-06, 2.6779e-07, -1.1194e-08, 2.7027e-10, -2.811e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687702B2/table-11")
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

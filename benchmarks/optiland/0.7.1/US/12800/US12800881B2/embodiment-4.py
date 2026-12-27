"""US12800881B2/embodiment-4: wide-angle lens, 6 elements, 3.01 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.01 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.8768, 1.0, (1.54, 44.8)),  # 1
    (11.0828, 1.766, None),
    (INF, 0.103, None),  # 3: stop
    (88.088, 1.093, (1.526, 55.9)),
    (-4.0583, 0.05, None),  # 5
    (-7.0844, 0.429, (1.664, 16.3)),
    (14.0599, 0.05, None),
    (6.5596, 2.494, (1.564, 30.2)),
    (6.6217, 0.072, None),
    (3.8385, 2.6, (1.553, 37.4)),  # 10
    (-2.7604, -1.413, None),
    (INF, 1.463, None),
    (2.7575, 1.141, (1.664, 16.3)),
    (1.7393, 2.275, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.471, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.592482, 3.53502e-02, -6.56122e-03, 1.08848e-03, -1.27685e-04, 9.77007e-06, -4.30384e-07, 8.3108e-09),
    2: (10.7509, 4.35497e-02, -4.76282e-03, 1.79197e-03, -7.61193e-04, 2.50536e-04, -2.97349e-05, 0.0),
    4: (90.0, 2.08995e-03, -1.08282e-03, -4.63613e-04, -6.01349e-04, 0.0, 0.0, 0.0),
    5: (0.58648, -3.88879e-02, 1.65953e-02, -1.06056e-02, 2.65834e-03, -2.76603e-04, 0.0, 0.0),
    6: (-4.37634, -4.25846e-02, 9.55191e-03, -5.32874e-03, 1.22784e-03, -8.93072e-06, 0.0, 0.0),
    7: (35.1199, -1.66377e-02, 7.41321e-04, 8.09677e-04, -1.80909e-04, 1.04432e-05, 0.0, 0.0),
    8: (1.69502, -1.56252e-02, 3.49159e-03, -5.03705e-04, 3.60103e-05, -9.57523e-07, 0.0, 0.0),
    9: (2.56599, -9.19897e-02, 2.59368e-02, -4.9878e-03, 6.38076e-04, -5.36494e-05, 2.66653e-06, -5.83561e-08),
    10: (-0.827979, -7.67066e-02, 2.18707e-02, -3.88834e-03, 4.50512e-04, -3.33773e-05, 1.4218e-06, -2.60772e-08),
    11: (-0.522618, 2.15197e-02, -3.91603e-03, 6.81484e-04, -7.53888e-05, 5.43516e-06, -2.37664e-07, 4.87224e-09),
    13: (-1.05409, -9.90748e-03, 1.55498e-03, -2.80955e-04, 3.11759e-05, -2.39709e-06, 1.0784e-07, -2.04739e-09),
    14: (-3.43848, 3.20353e-03, 3.72046e-04, -2.3553e-04, 3.68878e-05, -3.21782e-06, 1.50774e-07, -2.95582e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-4")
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

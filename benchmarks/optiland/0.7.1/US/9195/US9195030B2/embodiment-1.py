"""US9195030B2/embodiment-1: miniature camera lens, 6 elements, 4.42 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.42 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.367, None),  # 1: stop
    (1.817, 0.429, (1.544, 55.9)),
    (2.236, 0.232, None),
    (2.147, 0.39, (1.544, 55.9)),
    (4.512, 0.15, None),  # 5
    (-63.436, 0.378, (1.544, 55.9)),
    (-2.905, 0.142, None),
    (-1.633, 0.832, (1.65, 21.4)),
    (-4.852, 0.198, None),
    (2.076, 0.592, (1.544, 55.9)),  # 10
    (5.024, 0.865, None),
    (7.771, 0.522, (1.544, 55.9)),
    (1.917, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.241, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.75067, -2.4523e-02, -3.1171e-02, 1.3719e-01, -2.4171e-01, 1.9045e-01, -5.921e-02, 0.0),
    3: (1.5034, -8.3677e-02, 2.0068e-02, 1.6785e-02, -8.0961e-02, 7.9897e-02, -3.9e-02, 0.0),
    4: (-6.8711, -1.9832e-02, -3.7169e-02, -7.9339e-02, 1.4081e-01, -1.516e-01, 5.0291e-02, 0.0),
    5: (-21.669, -4.9049e-02, -1.7929e-01, 1.6379e-01, -2.2352e-01, 2.0092e-01, -5.7173e-02, 0.0),
    6: (-50.0, -6.233e-02, -7.3987e-02, -1.2189e-01, 1.874e-01, -2.0524e-02, -2.3335e-02, 0.0),
    7: (-7.7624, -3.5123e-02, -6.7515e-02, -5.4575e-03, 1.316e-01, -1.1427e-01, 3.1067e-02, 0.0),
    8: (-0.71219, 6.8397e-02, -1.0874e-01, 1.7993e-01, -1.477e-01, 6.609e-02, -1.2411e-02, 0.0),
    9: (3.3014, -8.2582e-02, 1.1206e-01, -7.5939e-02, 4.0333e-02, -1.1646e-02, 1.2966e-03, 0.0),
    10: (-10.927, 5.9095e-03, -1.8138e-02, 8.9963e-03, -2.2898e-03, 1.6464e-04, 2.891e-05, -5.0633e-06),
    11: (-6.5741, 2.3111e-02, -2.6683e-02, 1.2019e-02, -3.0187e-03, 4.1385e-04, -2.7995e-05, 6.8502e-07),
    12: (-20.538, -1.4548e-01, 7.297e-02, -2.6554e-02, 6.2848e-03, -8.565e-04, 6.1408e-05, -1.8165e-06),
    13: (-7.2425, -7.3396e-02, 3.2435e-02, -1.0178e-02, 2.036e-03, -2.5332e-04, 1.7448e-05, -4.992e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195030B2/embodiment-1")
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

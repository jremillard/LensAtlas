"""US9864171B2/embodiment-12: miniature camera lens, 5 elements, 6.31 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.31 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.632, 0.755, (1.535, 55.7)),  # 1
    (13.257, 0.093, None),
    (INF, 0.05, None),  # 3: stop
    (5.707, 0.2, (1.65, 21.4)),
    (2.086, 0.357, None),  # 5
    (14.345, 0.51, (1.65, 21.4)),
    (-36.287, 1.491, None),
    (2.398, 0.359, (1.535, 55.7)),
    (1.444, 0.377, None),
    (-6.488, 0.989, (1.608, 25.7)),  # 10
    (-6.048, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.31485, 2.0084e-03, 1.3223e-03, -1.034e-02, 9.4208e-03, -6.8221e-03, 0.0, 0.0),
    2: (39.838, -9.6194e-02, 2.261e-01, -2.5326e-01, 9.1522e-02, 1.0514e-02, -1.0716e-02, 0.0),
    4: (27.503, -2.7778e-01, 9.155e-01, -1.2984e+00, 9.576e-01, -3.6227e-01, 4.0832e-02, 0.0),
    5: (0.020935, -2.5094e-01, 9.7823e-01, -1.3545e+00, 1.1972e+00, -4.623e-01, 0.0, 0.0),
    6: (-90.0, -1.1137e-01, 8.4502e-02, 3.0266e-01, -6.2525e-01, 6.1337e-01, -2.3488e-01, 0.0),
    7: (90.0, -6.6429e-02, 6.1291e-02, 6.612e-02, -1.5674e-01, 1.5862e-01, -6.1417e-02, 0.0),
    8: (-15.671, -1.4882e-01, -4.2466e-02, 5.1917e-02, -8.8472e-03, -2.9685e-03, 1.8858e-03, -4.9013e-04),
    9: (-5.8371, -1.193e-01, 1.829e-03, 4.3888e-02, -3.0555e-02, 9.9863e-03, -1.6044e-03, 8.9846e-05),
    10: (-18.068, -6.3783e-02, 9.2746e-02, -5.0081e-02, 1.3103e-02, -2.0538e-03, 2.072e-04, -1.1354e-05),
    11: (-81.599, -9.5514e-02, 6.834e-02, -2.2359e-02, 3.5701e-03, -2.7202e-04, 3.3197e-06, 8.2454e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-12")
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

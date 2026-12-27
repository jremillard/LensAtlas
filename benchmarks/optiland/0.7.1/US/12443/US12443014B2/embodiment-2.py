"""US12443014B2/embodiment-2: telephoto lens, 5 elements, 22.88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 22.88 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.772, None),  # 1: stop
    (10.8291, 0.932, (1.544, 56)),
    (72.2629, 0.06, None),
    (7.999, 1.682, (1.544, 56)),
    (-99.9862, 0.268, None),  # 5
    (-150.5424, 0.53, (1.614, 26)),
    (28.1562, 0.06, None),
    (6.3471, 0.844, (1.639, 23.5)),
    (2.7175, 0.54, None),
    (6.251, 0.925, (1.68, 18.2)),  # 10
    (10.8505, 1.497, None),
    (INF, 0.73, None),
    (INF, 16.0, (1.517, 64.2)),
    (INF, 1.286, None),
    (INF, 0.333, (1.516, 64.1)),  # 15
    (INF, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.401386, 8.18243e-05, -1.61713e-05, 2.77923e-07, 1.14197e-08, 1.34004e-10, 0.0, 0.0),
    3: (-16.7469, 1.36675e-04, -6.77177e-06, 1.75006e-07, 1.53626e-08, 2.59226e-10, -2.9502e-11, 4.65264e-13),
    4: (-2.55537, 5.27502e-04, 9.02492e-06, 5.09654e-07, -7.92795e-08, 7.90484e-10, 2.15657e-10, -8.68532e-12),
    5: (-99.0, -9.41896e-05, 6.61456e-06, 1.50623e-07, 2.43775e-08, -7.72804e-10, -8.07556e-12, 0.0),
    6: (-99.0, -1.78838e-05, 1.96518e-05, -5.98939e-09, 2.16522e-09, 5.02417e-10, 1.83898e-11, 0.0),
    7: (45.1691, 1.53497e-03, -7.00012e-05, 4.93953e-06, -8.59909e-07, 6.03723e-08, -6.03907e-10, -5.93394e-11),
    8: (-5.0625, -3.36825e-03, 2.34443e-04, 1.06659e-05, -1.99261e-06, 1.0997e-07, -1.99719e-09, -3.46376e-11),
    9: (-1.12761, -3.73143e-03, 2.53025e-04, -1.59255e-05, 3.07888e-06, -7.34922e-08, -9.80743e-09, 3.28574e-10),
    10: (1.72767, 5.52862e-03, -2.71938e-04, -2.28692e-05, 3.70795e-06, -1.77682e-07, -6.40094e-10, 1.46652e-10),
    11: (4.30952, 3.90632e-03, -1.39545e-05, 4.67559e-06, -6.78343e-07, -1.38465e-07, 1.89143e-08, -4.87826e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12443014B2/embodiment-2")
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

"""US9277152B2/embodiment-4: miniature camera lens, 6 elements, 3.14 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.14 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.185, 0.34, (1.535, 55.7)),  # 1
    (2.774, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (1.722, 0.402, (1.544, 55.9)),
    (4.228, 0.144, None),  # 5
    (9.95, 0.338, (1.64, 23.3)),
    (3.605, 0.206, None),
    (-7.293, 0.45, (1.544, 55.9)),
    (-1.646, 0.345, None),
    (6.663, 0.37, (1.53, 55.8)),  # 10
    (3.004, 0.221, None),
    (1.38, 0.462, (1.535, 55.7)),
    (1.007, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.0762, 2.5038e-03, 1.1012e-01, -3.4046e-01, 4.2675e-01, -2.3773e-01, 0.0, 0.0),
    2: (1.2428, -4.2034e-01, 8.2615e-01, -1.6439e+00, 2.0656e+00, -1.2291e+00, 0.0, 0.0),
    4: (0.81919, -4.1665e-01, 6.2441e-01, -1.3433e+00, 1.8205e+00, -1.3491e+00, -9.8433e-02, 0.0),
    5: (17.566, -3.2052e-01, -2.854e-02, 2.5969e-01, -6.5996e-01, 6.4214e-01, -4.1222e-01, 0.0),
    6: (1.7751, -3.2484e-01, 1.303e-02, 2.9339e-01, -1.7576e-02, -2.7641e-01, 1.7876e-01, 0.0),
    7: (-10.0, -8.9809e-02, 4.5547e-02, 1.0847e-01, -1.5147e-01, 5.2428e-02, 1.6392e-02, 0.0),
    8: (3.0, 7.2043e-02, -5.5384e-02, 3.8333e-01, -7.3502e-01, 6.0032e-01, -1.9542e-01, 0.0),
    9: (-10.0, -2.0564e-01, 2.8057e-01, -1.7492e-01, 1.2171e-01, -4.2792e-02, -2.7381e-03, 0.0),
    10: (-10.0, 8.3844e-02, -2.1547e-01, 1.4031e-01, -4.4572e-02, 1.7226e-03, 4.0977e-04, 0.0),
    11: (-10.0, 1.4598e-01, -3.2036e-01, 2.9409e-01, -1.6989e-01, 6.0058e-02, -1.1968e-02, 1.0239e-03),
    12: (-2.0085, -2.2342e-01, 3.4061e-02, 1.9776e-02, -1.045e-02, 2.1787e-03, -2.1489e-04, 7.7919e-06),
    13: (-2.3577, -1.9731e-01, 1.0368e-01, -4.385e-02, 1.2964e-02, -2.384e-03, 2.4281e-04, -1.042e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9277152B2/embodiment-4")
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

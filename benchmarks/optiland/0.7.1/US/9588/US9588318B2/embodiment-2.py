"""US9588318B2/embodiment-2: miniature camera lens, 6 elements, 4.76 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.76 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.322, None),  # 1: stop
    (1.673, 0.53, (1.544, 55.9)),
    (17.663, 0.043, None),
    (6.139, 0.198, (1.639, 23.5)),
    (2.575, 0.341, None),  # 5
    (120.746, 0.636, (1.544, 55.9)),
    (-20.094, 0.41, None),
    (INF, 0.508, (1.639, 23.5)),
    (44.027, 0.198, None),
    (3.912, 0.32, (1.544, 55.9)),  # 10
    (4.445, 0.441, None),
    (3.155, 0.849, (1.535, 55.7)),
    (1.725, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.4997, -1.7841e-02, 8.2716e-02, -3.729e-01, 8.6497e-01, -1.1321e+00, 7.7682e-01, -2.2099e-01),
    3: (-41.136, -1.0373e-01, 2.762e-01, -2.5453e-01, -1.1512e-01, 4.7571e-01, -3.9748e-01, 1.0377e-01),
    4: (-8.4623, -1.7629e-01, 4.1988e-01, -3.2418e-01, -3.3651e-01, 1.0234e+00, -8.8408e-01, 2.6366e-01),
    5: (-16.832, 3.3327e-02, 6.686e-02, 7.9112e-02, -4.0125e-01, 6.5046e-01, -4.4405e-01, 1.1374e-01),
    6: (-30.967, -5.3358e-02, 4.6274e-02, -1.8924e-01, 4.6722e-01, -6.3843e-01, 4.659e-01, -1.2913e-01),
    7: (5.0, -4.676e-02, 2.65e-02, -5.4834e-02, 4.073e-02, 3.7354e-04, -1.5313e-02, 6.8055e-03),
    8: (0.0, -5.1927e-02, 5.7907e-02, -1.124e-01, 1.1977e-01, -8.7292e-02, 3.6112e-02, -6.6351e-03),
    9: (-9.9999, -6.9381e-05, -7.1957e-02, 8.4056e-02, -5.6594e-02, 2.217e-02, -4.6778e-03, 4.0809e-04),
    10: (-28.927, 1.6612e-01, -2.1383e-01, 1.2611e-01, -4.8334e-02, 1.0573e-02, -1.1223e-03, 4.2552e-05),
    11: (-86.029, 1.5015e-01, -1.5579e-01, 7.6436e-02, -2.4365e-02, 4.7816e-03, -5.0537e-04, 2.1796e-05),
    12: (-1.4835, -1.7369e-01, 5.6578e-02, -1.1491e-02, 1.8657e-03, -2.2705e-04, 1.666e-05, -5.2659e-07),
    13: (-4.6685, -8.5113e-02, 3.0048e-02, -8.0922e-03, 1.4444e-03, -1.5946e-04, 9.7918e-06, -2.5276e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-2")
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

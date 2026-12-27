"""US10101561B2/embodiment-1: miniature camera lens, 5 elements, 3.38 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 3.38 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.21, None),  # 1
    (INF, -0.21, None),  # 2: stop
    (1.186, 0.472, (1.544, 56)),
    (8.675, 0.03, None),
    (28.471, 0.235, (1.65, 21.4)),  # 5
    (3.203, 0.308, None),
    (94.217, 0.253, (1.65, 21.4)),
    (13.49, 0.395, None),
    (-7.631, 0.592, (1.544, 56)),
    (-1.149, 0.33, None),  # 10
    (-21.004, 0.3, (1.544, 56)),
    (1.168, 0.387, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.9299, 5.625e-01, -9.2991e-01, 1.4921e+00, -1.6421e+00, 9.5937e-01, -5.3793e-01),
    4: (113.9, -1.8825e-01, -3.4601e-01, 6.1631e+00, -2.0997e+01, 2.8648e+01, -1.4661e+01),
    5: (-65.622, -9.325e-02, 1.9641e-01, 4.045e+00, -1.4988e+01, 2.0498e+01, -9.7457e+00),
    6: (10.532, 1.8756e-02, 5.4618e-01, -1.289e+00, 3.9565e+00, -6.9669e+00, 5.585e+00),
    7: (-108.96, -3.0017e-01, -2.4961e-01, 1.6143e+00, -4.8376e+00, 8.1772e+00, -5.5458e+00),
    8: (-153.43, -2.0768e-01, -2.0149e-01, 7.6873e-01, -1.4405e+00, 1.7082e+00, -7.7109e-01),
    9: (11.451, 1.0672e-01, -1.4174e-01, -6.03e-03, 2.4152e-02, 5.928e-03, -4.05e-03),
    10: (-6.4057, -4.812e-02, 2.3596e-01, -3.5003e-01, 2.395e-01, -7.946e-02, 1.0127e-02),
    11: (-95.351, -1.1037e-01, -1.967e-02, 5.6647e-02, -2.322e-02, 3.862e-03, -2.3e-04),
    12: (-6.4916, -1.4379e-01, 7.4429e-02, -2.916e-02, 7.202e-03, -9.6e-04, 5.1e-05),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10101561B2/embodiment-1")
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

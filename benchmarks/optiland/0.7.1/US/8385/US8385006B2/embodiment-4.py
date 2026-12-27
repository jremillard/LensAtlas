"""US8385006B2/embodiment-4: miniature camera lens, 6 elements, 4.46 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.46 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.83491, 0.57, (1.544, 55.9)),  # 1
    (-23.4882, -0.049, None),
    (INF, 0.18, None),  # 3: stop
    (-18.6567, 0.278, (1.632, 23.4)),
    (4.7578, 0.259, None),  # 5
    (2.3473, 0.284, (1.544, 55.9)),
    (3.0748, 0.47, None),
    (-1.58033, 0.357, (1.632, 23.4)),
    (-2.24068, 0.065, None),
    (3.406, 0.627, (1.544, 55.9)),  # 10
    (3.3472, 0.2, None),
    (1.59162, 0.596, (1.544, 55.9)),
    (1.58829, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.449, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.65931, -9.33154e-03, -2.82703e-02, -6.36889e-03, -2.64375e-02, 5.55531e-04, 0.0),
    2: (-1.0, -5.99498e-02, -1.04837e-02, 9.21343e-03, -3.54169e-02, 1.40931e-02, 0.0),
    4: (0.0, 3.56275e-04, 1.07852e-01, -4.23176e-02, -2.17657e-02, 3.60678e-02, 0.0),
    5: (-19.2119, 2.01891e-02, 5.59198e-02, 1.28756e-01, -2.55367e-01, 1.43016e-01, 0.0),
    6: (-1.0, -9.76301e-02, -1.01631e-02, -2.71467e-02, 7.9039e-03, -3.66838e-03, 0.0),
    7: (-1.0, -1.95864e-02, -5.59234e-02, 1.2484e-02, -1.65455e-02, -6.26253e-04, 0.0),
    8: (-3.06731, 2.52984e-02, 4.11863e-02, -3.81793e-02, 2.4577e-02, -2.34361e-02, 0.0),
    9: (0.971501, -8.07438e-03, 8.44757e-02, -3.20353e-02, 6.6838e-03, -2.64461e-04, 0.0),
    10: (-1.76892, -7.09127e-02, 2.70982e-03, 6.68203e-04, -1.93334e-03, -2.4356e-04, 0.0),
    11: (0.0, -5.46082e-02, 2.7161e-03, -2.58205e-04, -1.85881e-04, 2.15888e-05, 0.0),
    12: (-7.70613, -8.39249e-02, 9.14098e-03, 5.01978e-04, -4.07349e-05, -5.73868e-06, 0.0),
    13: (-6.69083, -6.76588e-02, 9.24683e-03, -1.51491e-03, 6.33452e-05, 1.98123e-05, -1.50566e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8385006B2/embodiment-4")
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

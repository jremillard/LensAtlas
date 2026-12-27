"""US8804252B2/embodiment-6: miniature camera lens, 4 elements, 1.48 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.48 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.145, None),  # 1: stop
    (0.73598, 0.39, (1.603, 38)),
    (2.73522, 0.053, None),
    (1.08457, 0.2, (1.65, 21.4)),
    (0.56436, 0.138, None),  # 5
    (31.1544, 0.351, (1.535, 56.3)),
    (-0.45441, 0.03, None),
    (-4.7244, 0.25, (1.535, 56.3)),
    (0.71251, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.128, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.04809, 7.40231e-01, 4.7416e-01, -1.16031e-01, 8.62705e+00, 0.0, 0.0, 0.0),
    3: (-63.5545, -6.51617e-01, -1.3783e+00, 3.00943e+01, -1.15877e+02, 0.0, 0.0, 0.0),
    4: (-20.0, -1.15056e+00, -2.76483e+01, 2.27942e+02, -9.32328e+02, 1.5913e+03, 0.0, 0.0),
    5: (0.174648, -2.18405e+00, -2.21203e+01, 1.21558e+02, -5.03908e+02, 1.05641e+03, 0.0, 0.0),
    6: (-37.8418, 1.50514e+00, -1.02063e+01, 5.52965e+01, -6.80588e+02, 2.75735e+03, 5.25313e+03, -4.12731e+04),
    7: (-5.58995, -2.03365e+00, 2.54784e+01, -1.41181e+02, 2.37333e+02, 3.04787e+03, -5.56996e+03, -2.41286e+04),
    8: (-90.0, -9.9623e-01, -3.25348e+00, 3.28722e+01, 8.1732e+01, -1.76714e+03, 1.21271e+04, -3.16383e+04),
    9: (0.328192, -5.50619e+00, 2.18542e+01, -8.0825e+01, 1.16797e+02, 2.16402e+02, -1.08771e+03, 9.16376e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8804252B2/embodiment-6")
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

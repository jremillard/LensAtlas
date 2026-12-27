"""US10175454B2/embodiment-1: wide-angle lens, 6 elements, 2.15 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.15 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.146, 3.077, (1.755, 45.6)),  # 1
    (4.312, 4.866, None),
    (-5.576, 2.955, (1.614, 26)),
    (-4.919, 2.378, None),
    (6.611, 2.565, (1.544, 56)),  # 5
    (-3.092, 0.02, None),
    (INF, 0.162, None),  # 7: stop
    (11.662, 0.577, (1.65, 21.5)),
    (2.146, 0.135, None),
    (3.515, 1.402, (1.511, 56.8)),  # 10
    (-3.573, 1.44, None),
    (98.704, 0.6, (1.65, 21.5)),
    (3.329, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.419, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.3533, 2.2489e-05, 5.8681e-07, -9.6776e-09, 3.9938e-11, 0.0, 0.0, 0.0),
    2: (0.056818, -5.3012e-04, 4.5734e-05, -8.3068e-07, 2.436e-09, 0.0, 0.0, 0.0),
    3: (-2.6533, -1.8611e-03, 1.9351e-04, -2.1843e-05, 1.1488e-06, -2.1732e-08, 0.0, 0.0),
    4: (-4.2326, -2.1119e-03, 1.6309e-04, -1.304e-05, 6.2996e-07, -1.1252e-08, 0.0, 0.0),
    5: (-20.828, 8.2407e-03, -2.0872e-03, 3.3948e-04, -4.1197e-05, 0.0, 0.0, 0.0),
    6: (-20.424, -4.8469e-02, 5.3294e-02, -4.3938e-02, 2.1678e-02, -5.8181e-03, 6.5132e-04, 0.0),
    8: (72.839, -4.8965e-02, 4.1386e-02, -4.9556e-02, 2.8961e-02, -8.1163e-03, 0.0, 0.0),
    9: (-2.508, -8.4187e-02, 1.0537e-01, -8.6177e-02, 4.2417e-02, -1.3818e-02, 2.1471e-03, 0.0),
    10: (1.5333, -3.2064e-02, 5.2568e-02, -2.4857e-02, 9.9452e-04, 2.8544e-03, -8.7852e-04, 7.281e-05),
    11: (-6.5379, -1.9314e-02, 4.9475e-03, 1.013e-02, -1.1543e-02, 6.4454e-03, -1.4028e-03, 8.5653e-05),
    12: (99.0, -1.1134e-01, 3.0394e-02, -1.2282e-02, 6.411e-03, -2.7492e-03, 5.7974e-04, -4.2797e-05),
    13: (-11.86, -6.1832e-02, 1.4254e-02, -1.9651e-03, 1.3821e-05, 2.422e-05, -2.8485e-06, 1.4957e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175454B2/embodiment-1")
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

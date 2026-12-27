"""US8335043B2/table-28: miniature camera lens, 6 elements, 5.99 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.99 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.739133, 1.352, (1.514, 56.8)),  # 1
    (1.161539, 0.854, None),
    (13.47873, 0.843, (1.535, 56.3)),
    (83.196274, 0.228, None),
    (INF, 0.07, None),  # 5: stop
    (17.582431, 0.773, (1.514, 56.8)),
    (-43.198583, 0.07, None),
    (5.219309, 1.581, (1.713, 53.8)),
    (-2.684475, 0.1, None),
    (-6.820585, 0.752, (1.65, 21.4)),  # 10
    (3.906764, 0.734, None),
    (3.335418, 0.642, (1.634, 23.8)),
    (2.915303, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.31178, 5.09197e-02, -1.36667e-02, 1.19585e-03, -4.20931e-05),
    2: (-1.65683, 5.64851e-02, -2.24879e-02, -7.53875e-04, 4.71513e-03),
    3: (90.0, 1.11016e-02, 7.58376e-03, 1.96215e-03, 9.57859e-04),
    4: (90.0, 3.64673e-02, 3.20214e-02, -1.826e-02, 1.07541e-02),
    6: (135.046, 2.45638e-02, -2.40181e-03, 1.02145e-02, -4.76411e-03),
    7: (200.0, -4.80576e-03, 2.72471e-03, -5.36217e-04, 8.7336e-04),
    10: (10.1071, -5.1553e-02, 2.14605e-04, 1.85824e-03, -1.06998e-04),
    11: (-30.4677, -1.18999e-02, -4.43326e-03, 3.28013e-04, 7.086e-05),
    12: (-71.5274, -4.07365e-02, 1.87153e-02, -3.53806e-03, 2.27652e-04),
    13: (-146.53, -8.28835e-02, 2.15322e-02, -1.4382e-03, 2.23006e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8335043B2/table-28")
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

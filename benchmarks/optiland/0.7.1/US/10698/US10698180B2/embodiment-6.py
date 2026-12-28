"""US10698180B2/embodiment-6: wide-angle lens, 7 elements, 0.91 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.91 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.197, 1.1, (1.904, 31.4)),  # 1
    (3.224, 1.924, None),
    (13.176, 0.874, (1.544, 55.9)),
    (1.29, 1.496, None),
    (40.467, 2.841, (1.582, 30.2)),  # 5
    (-3.82, 1.097, None),
    (INF, -0.004, None),  # 7: stop
    (5.117, 1.82, (1.804, 46.6)),
    (-8.607, 0.207, None),
    (9.306, 0.943, (1.639, 23.5)),  # 10
    (0.603, 0.03, (1.485, 53.2)),
    (0.54, 3.3, (1.544, 55.9)),
    (-1.429, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-21.813, -3.1241e-03, 3.4584e-03, -8.6789e-04, 8.642e-05, -3.1689e-06),
    4: (-1.0074, 1.024e-02, 2.7907e-02, -4.9716e-04, -1.265e-03, -2.756e-04),
    5: (-53.279, -2.8779e-04, -3.5875e-03, 2.388e-03, -1.3719e-03, 0.0),
    6: (3.2207, 5.2359e-04, -3.8573e-04, -1.133e-04, 3.4059e-04, 0.0),
    10: (-26.771, -5.2804e-02, 2.4894e-02, -1.2158e-02, 2.8156e-03, 0.0),
    11: (-1.4684, -2.0252e-01, 2.7568e-01, -1.7643e-01, 5.8621e-02, -8.3843e-03),
    12: (-1.3603, -5.0222e-01, 6.6757e-01, -4.1645e-01, 1.3312e-01, -1.7975e-02),
    13: (-4.0687, -3.4544e-02, 1.3373e-02, -2.9881e-03, 2.9995e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698180B2/embodiment-6")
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

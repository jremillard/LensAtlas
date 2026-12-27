"""US9335522B2/embodiment-6: wide-angle lens, 6 elements, 2.68 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.68 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.294, 0.362, (1.535, 55.7)),  # 1
    (-73.965, 0.05, None),
    (INF, 0.102, None),  # 3: stop
    (3.297, 0.257, (1.639, 23.5)),
    (2.593, 0.212, None),  # 5
    (24.021, 0.63, (1.544, 55.9)),
    (-1.484, 0.335, None),
    (-0.555, 0.292, (1.65, 21.4)),
    (-1.176, 0.05, None),
    (1.655, 0.503, (1.544, 55.9)),  # 10
    (62.182, 0.107, None),
    (0.796, 0.381, (1.535, 55.7)),
    (0.694, 0.7, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.197, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.59052, -3.4576e-02, -2.901e-02, 3.2161e-02, -8.3464e-02, 0.0, 0.0, 0.0),
    2: (-90.0, -1.5018e-01, 1.8868e-01, -3.1467e-01, 1.4791e-01, 0.0, 0.0, 0.0),
    4: (-12.409, -2.633e-01, 1.9743e-01, -1.4566e-01, -1.932e-01, 0.0, 0.0, 0.0),
    5: (-14.795, -1.9025e-01, 8.8017e-02, -3.3703e-01, 6.6534e-01, -5.0733e-01, 0.0, 0.0),
    6: (-90.0, -9.4103e-02, -2.1095e-01, 7.6987e-01, -2.4226e+00, 3.5134e+00, -1.7116e+00, 0.0),
    7: (1.0237, 2.3114e-02, -1.9784e-01, 4.2743e-01, -5.2503e-01, 8.3439e-03, 3.3499e-01, -5.1143e-04),
    8: (-1.172, 5.5203e-01, -1.6449e+00, 3.2564e+00, -4.4693e+00, 3.4664e+00, -1.0295e+00, -3.5569e-05),
    9: (-1.0084, -3.4267e-02, 7.1264e-02, -1.36e-01, 1.732e-01, -9.1062e-02, 2.0744e-02, 0.0),
    10: (-8.9211, 1.1582e-01, -7.3613e-02, 4.8594e-03, 3.3333e-03, -7.1246e-04, 1.072e-05, 0.0),
    11: (90.0, 2.8197e-01, -1.9848e-01, 5.2537e-02, -3.2388e-03, -9.3312e-04, 1.1959e-04, 0.0),
    12: (-3.8206, -2.84e-02, -8.3572e-02, 3.2041e-02, 4.0962e-03, -4.0023e-03, 7.1728e-04, -4.1569e-05),
    13: (-3.2682, -2.0288e-02, -7.321e-02, 4.9387e-02, -1.5258e-02, 2.5578e-03, -2.2612e-04, 8.2122e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335522B2/embodiment-6")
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

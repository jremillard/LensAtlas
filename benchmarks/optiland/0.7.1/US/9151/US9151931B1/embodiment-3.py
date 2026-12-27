"""US9151931B1/embodiment-3: miniature camera lens, 5 elements, 4.17 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.17 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.277, None),  # 1: stop
    (1.495, 0.481, (1.535, 56.3)),
    (-43.564, 0.11, None),
    (5.006, 0.24, (1.632, 23.4)),
    (1.69, 0.547, None),  # 5
    (-8.663, 1.021, (1.535, 56.3)),
    (-7.893, 0.272, None),
    (1.853, 0.4, (1.544, 55.8)),
    (15.385, 0.591, None),
    (-2.071, 0.4, (1.535, 56.3)),  # 10
    (5.573, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.31559, 4.5787e-04, 1.1007e-02, -4.9525e-03, 1.1544e-02, -3.6632e-03, 3.732e-02, -3.0663e-02),
    3: (90.0, 1.087e-02, 5.2397e-02, -2.0126e-02, -7.5623e-02, 8.4265e-02, 5.7021e-02, -1.1318e-01),
    4: (-90.0, -2.3916e-02, 7.1763e-02, -3.3714e-02, -1.2212e-01, -1.559e-02, 3.3957e-01, -3.3263e-01),
    5: (-2.1952, -3.9144e-02, 1.9616e-01, -1.1029e-01, -3.8904e-02, 1.4312e-01, -4.4844e-02, -2.1569e-02),
    6: (28.255, -9.7931e-02, 1.4339e-01, -4.8213e-01, 9.1448e-01, -1.0105e+00, 5.9194e-01, -1.335e-01),
    7: (24.024, -2.9503e-01, 2.535e-01, -2.4208e-01, 1.784e-01, -8.7256e-02, 2.3927e-02, -2.7445e-03),
    8: (-7.2128, -6.6752e-02, 4.3259e-02, -8.5244e-02, 5.259e-02, -2.0285e-02, 4.4273e-03, -3.2802e-04),
    9: (4.8697, 6.5691e-02, -3.621e-02, -1.7648e-02, 1.5768e-02, -3.9948e-03, 3.7682e-04, -6.052e-06),
    10: (-0.30778, -5.6704e-02, 3.9936e-02, 1.5561e-02, -1.3025e-02, 3.3856e-03, -4.0521e-04, 1.9181e-05),
    11: (3.4082, -1.0689e-01, 3.3711e-02, -6.2726e-03, -9.6255e-04, 7.2812e-04, -1.2053e-04, 6.5071e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-3")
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

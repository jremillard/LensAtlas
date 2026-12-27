"""US9366841B2/example-6: miniature camera lens, 6 elements, 3.47 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.47 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.922, 0.589, (1.535, 56.1)),
    (-13.833, 0.042, None),
    (2.396, 0.318, (1.6355, 24)),
    (1.331, 0.282, None),  # 5
    (3.827, 0.464, (1.535, 56.1)),
    (-14.19, 0.287, None),
    (-1.133, 0.337, (1.6355, 24)),
    (-1.899, 0.027, None),
    (1.932, 0.538, (1.535, 56.1)),  # 10
    (-1.746, 0.14, None),
    (-2.109, 0.43, (1.535, 56.1)),
    (1.765, 0.17, None),
    (INF, 0.145, (1.5168, 64.2)),
    (INF, 0.685, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.372e-04, 3.222e-02, -3.71e-01, 9.753e-01, -1.152e+00, 4.579e-01, 0.0),
    3: (0.0, -8.737e-02, 2.495e-01, -5.841e-01, 6.647e-01, -5.936e-01, 2.383e-01, 0.0),
    4: (-35.91, -3.104e-02, 4.152e-02, 5.876e-02, -4.794e-01, 3.343e-01, 0.0, 0.0),
    5: (-5.121, -5.003e-02, 8.329e-02, -1.184e-02, -2.476e-01, 1.674e-01, 0.0, 0.0),
    6: (0.0, -1.298e-01, -6.014e-02, -4.986e-02, 1.15e-01, 2.359e-02, 0.0, 0.0),
    7: (0.0, -8.535e-02, 9.285e-03, -3.3e-01, 2.329e-01, 7.564e-02, 0.0, 0.0),
    8: (0.0, 4.836e-01, -3.244e-01, 4.336e-02, 1.295e-01, 1.734e-02, -2.172e-02, 0.0),
    9: (-0.1991, -3.706e-02, 1.419e-01, -2.192e-02, -2.743e-02, 1.052e-02, 0.0, 0.0),
    10: (-9.688, -1.096e-01, 5.499e-02, -5.287e-02, 5.087e-03, 3.761e-03, -4.067e-05, 0.0),
    11: (-15.92, 1.307e-01, -6.968e-02, 2.086e-03, 3.349e-03, 5.275e-04, -2.942e-04, 0.0),
    12: (-9.191, 6.745e-03, 9.064e-03, -1.192e-03, -5.723e-04, 1.291e-05, 5.359e-05, -7.482e-06),
    13: (-14.88, -5.052e-02, 1.03e-02, -3.739e-03, 9.132e-05, 1.21e-04, 6.264e-06, -3.257e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366841B2/example-6")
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

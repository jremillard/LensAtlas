"""US12736779B2/table-3: miniature camera lens, 8 elements, 6.257 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-72.492, 0.8, (1.7725, 49.62)),  # 1
    (4.854, 2.567, None),
    (131.992, 2.94, (1.6561, 21.24)),
    (-12.058, 0.232, None),
    (INF, 1.392, None),  # 5: stop
    (21.594, 2.97, (1.7421, 49.25)),
    (-7.151, 0.5, None),
    (-10.583, 1.0, (1.6561, 21.24)),
    (23.664, 0.164, None),
    (-35.241, 3.0, (1.5365, 56.5)),  # 10
    (-6.418, 0.1, None),
    (9.073, 1.621, (1.6561, 21.24)),
    (5.055, 1.005, None),
    (48.774, 2.82, (1.5365, 56.5)),
    (-9.085, 0.449, None),  # 15
    (110.243, 2.923, (1.5365, 56.5)),
    (33.53, 0.8, None),
    (INF, 0.9, (1.5168, 64.17)),
    (INF, 2.9, None),
    (INF, 0.455, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.393e-05, 8.02e-07, 1.708e-06, -5.764e-08),
    4: (0.0, -6.786e-05, 1.848e-05, 3.087e-07, -2.529e-08),
    6: (0.0, -5.78e-04, 2.606e-05, -2.412e-07, 6.577e-11),
    7: (0.0, 1.142e-03, -5.963e-05, 2.599e-06, -3.499e-08),
    8: (0.0, 1.046e-03, -1.363e-04, 7.514e-06, -1.974e-07),
    9: (0.0, 1.509e-03, -1.057e-04, 3.209e-06, -4.747e-08),
    10: (0.0, 4.908e-03, -2.133e-04, 5.334e-06, -4.386e-08),
    11: (0.0, 2.708e-03, -7.157e-05, 2.351e-06, -5.909e-09),
    12: (0.0, -4.284e-03, 1.656e-04, -1.379e-06, -3.702e-08),
    13: (0.0, -6.276e-03, 2.885e-04, -1.402e-05, 6.121e-07),
    14: (0.0, 2.674e-03, -1.955e-04, 9.093e-06, -1.632e-07),
    15: (0.0, 1.873e-03, -6.9e-06, 1.593e-06, -7.461e-08),
    16: (0.0, -7.059e-04, 6.938e-05, -1.151e-06, -2.158e-08),
    17: (0.0, -1.594e-03, 6.121e-05, -1.553e-06, 8.457e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736779B2/table-3")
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

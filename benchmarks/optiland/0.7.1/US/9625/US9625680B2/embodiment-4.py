"""US9625680B2/embodiment-4: wide-angle lens, 5 elements, 2.79 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.79 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.797, 0.376, (1.544, 55.9)),  # 1
    (3.795, 0.044, None),
    (INF, 0.281, None),  # 3: stop
    (4.135, 0.43, (1.544, 55.9)),
    (-4.477, 0.135, None),  # 5
    (-0.943, 0.626, (1.544, 55.9)),
    (-1.241, 0.04, None),
    (9.697, 0.371, (1.639, 23.5)),
    (4.585, 0.05, None),
    (1.336, 0.65, (1.639, 23.5)),  # 10
    (1.407, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.98616, -1.133e-02, -1.6612e-01, -9.7745e-01, 7.0109e+00, -1.9168e+01, 2.3054e+01, -1.0562e+01),
    2: (1.0, -1.3834e-01, -3.1947e-01, 4.3708e+00, -3.1066e+01, 9.8574e+01, -1.5142e+02, 9.1587e+01),
    4: (5.0, -8.7731e-02, -1.6465e+00, 8.6125e+00, -3.8862e+01, 9.7613e+01, -1.5035e+02, 1.0362e+02),
    5: (-11.413, 4.3373e-02, -2.1073e+00, 1.0357e+01, -3.1763e+01, 5.5495e+01, -5.2869e+01, 2.1152e+01),
    6: (-6.1161, -3.4752e-01, -7.0127e-01, 6.5008e+00, -1.2832e+01, 1.1965e+01, -5.5885e+00, 1.0259e+00),
    7: (-0.39859, -3.0266e+00, 1.4216e+01, -3.6008e+01, 5.3665e+01, -4.5518e+01, 2.0338e+01, -3.7356e+00),
    8: (-1.0, -3.5553e+00, 1.284e+01, -2.7088e+01, 3.2576e+01, -2.1998e+01, 7.8304e+00, -1.155e+00),
    9: (-10.0, -1.1414e+00, 2.575e+00, -3.5668e+00, 2.8468e+00, -1.2761e+00, 3.019e-01, -2.958e-02),
    10: (-23.828, 1.7768e-01, -1.7138e-01, 7.5002e-02, -1.8137e-02, 2.3567e-03, -1.3132e-04, 0.0),
    11: (-10.735, 7.7226e-02, -5.9657e-02, 1.9375e-02, -3.4569e-03, 3.2765e-04, -1.3322e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-4")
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

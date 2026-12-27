"""US9001435B2/embodiment-7: miniature camera lens, 5 elements, 3.65 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.335, None),  # 1: stop
    (1.36, 0.651, (1.544, 55.9)),
    (14.128, 0.052, None),
    (-13.428, 0.232, (1.639, 23.5)),
    (8.355, 0.414, None),  # 5
    (-12.759, 0.278, (1.64, 23.3)),
    (17.857, 0.268, None),
    (28.323, 0.402, (1.64, 23.3)),
    (81.301, 0.107, None),
    (1.827, 0.945, (1.53, 55.8)),  # 10
    (1.5, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.099122, -4.2249e-02, 1.7452e-01, -4.5621e-01, 5.6813e-01, -3.0068e-01, 6.5859e-03, 0.0),
    3: (5.0, -3.7444e-02, -2.2847e-01, 1.1928e+00, -2.3574e+00, 1.9735e+00, -6.3081e-01, 0.0),
    4: (-10.0, -1.5358e-02, 1.4991e-03, 7.8695e-01, -1.9761e+00, 1.8263e+00, -5.6829e-01, 0.0),
    5: (-0.037699, 2.8688e-02, 2.1101e-01, -1.2676e-01, -3.8151e-02, -6.9743e-02, 2.7078e-01, 0.0),
    6: (5.0, -2.7344e-01, -1.4421e-02, -2.2176e-01, 3.0463e+00, -8.7135e+00, 1.0096e+01, -4.1658e+00),
    7: (-29.3, -2.4311e-01, 3.1768e-02, -8.3165e-01, 3.0122e+00, -4.566e+00, 3.3056e+00, -8.9853e-01),
    8: (-1.2737, 3.486e-01, -8.3901e-01, 8.5896e-01, -6.3017e-01, 2.6739e-01, -5.4179e-02, 4.8403e-03),
    9: (-10.0, 1.5067e-01, -2.3056e-01, 1.3261e-01, -5.7555e-02, 2.0305e-02, -4.2753e-03, 3.51e-04),
    10: (-3.2135, -3.6732e-01, 2.5417e-01, -1.017e-01, 2.608e-02, -4.1745e-03, 3.7793e-04, -1.4817e-05),
    11: (-3.7366, -1.8318e-01, 1.1152e-01, -5.4709e-02, 1.761e-02, -3.3634e-03, 3.4201e-04, -1.4198e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-7")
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

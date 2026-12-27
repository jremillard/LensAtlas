"""US10690886B2/embodiment-6: miniature camera lens, 7 elements, 4.78 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.78 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.527, None),  # 1: stop
    (1.755, 0.725, (1.545, 56)),
    (7.054, 0.079, None),
    (7.496, 0.26, (1.669, 19.5)),
    (3.527, 0.224, None),  # 5
    (INF, -0.006, None),
    (5.842, 0.404, (1.544, 56)),
    (13.509, 0.253, None),
    (19.945, 0.33, (1.669, 19.5)),
    (8.876, 0.24, None),  # 10
    (317.828, 0.33, (1.58, 34.5)),
    (12.351, 0.225, None),
    (3.685, 0.66, (1.558, 44.6)),
    (-4.272, 0.374, None),
    (-5.599, 0.395, (1.544, 55.8)),  # 15
    (2.088, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.56891, 9.6457e-03, 1.6475e-02, -2.2463e-02, 1.856e-02, -6.6929e-03, 0.0, 0.0),
    3: (7.3096, -3.9633e-02, 5.8963e-02, -4.1481e-02, -7.7651e-03, 1.8559e-02, -5.693e-03, 0.0),
    4: (7.4465, -6.696e-02, 1.1616e-01, -6.99e-02, -1.4289e-02, 4.1193e-02, -1.2546e-02, 0.0),
    5: (-0.30568, -4.8047e-02, 9.1524e-02, -3.2348e-02, -3.772e-02, 5.045e-02, -9.0732e-03, 0.0),
    7: (19.16, -6.6781e-02, 2.1488e-02, -1.1186e-02, -1.886e-02, 1.3007e-02, 1.9008e-04, 0.0),
    8: (77.611, -7.4411e-02, 2.5157e-02, -3.1757e-02, 2.064e-02, -1.505e-02, 3.5206e-03, 0.0),
    9: (59.811, -1.4593e-01, 4.8009e-02, -1.4173e-01, 1.9962e-01, -1.4397e-01, 3.8849e-02, 0.0),
    10: (23.465, -1.2851e-01, 7.6748e-02, -1.3007e-01, 1.2476e-01, -6.4967e-02, 1.4106e-02, 0.0),
    11: (-99.0, -1.3363e-01, 1.5347e-01, -1.049e-01, 3.8651e-02, -7.5008e-03, -5.5164e-05, 0.0),
    12: (-99.0, -2.1045e-01, 1.1233e-01, -4.2774e-03, -1.2633e-02, 3.1062e-03, -4.5884e-05, -3.4596e-05),
    13: (-26.292, 9.5238e-03, -1.5386e-01, 1.3103e-01, -5.9287e-02, 1.5063e-02, -1.9704e-03, 1.0261e-04),
    14: (0.016795, 1.3809e-01, -1.807e-01, 9.9813e-02, -2.9953e-02, 5.1106e-03, -4.6612e-04, 1.7613e-05),
    15: (0.18229, -1.6578e-01, 6.2476e-02, -7.8548e-03, -9.8665e-05, 1.2284e-04, -1.1552e-05, 3.5302e-07),
    16: (-14.4, -1.1631e-01, 5.6557e-02, -1.7062e-02, 3.1839e-03, -3.7189e-04, 2.4651e-05, -6.9084e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-6")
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

"""US9052491B2/embodiment-7: miniature camera lens, 5 elements, 5.01 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.01 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.555, None),  # 1: stop
    (1.84, 0.873, (1.544, 55.9)),
    (17.644, 0.05, None),
    (10.784, 0.24, (1.64, 23.3)),
    (3.291, 0.502, None),  # 5
    (35.3, 0.475, (1.544, 55.9)),
    (-21.254, 0.755, None),
    (22.719, 0.674, (1.64, 23.3)),
    (8.619, 0.142, None),
    (2.619, 1.0, (1.535, 55.7)),  # 10
    (1.972, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17825, -8.3116e-03, 5.5574e-03, 3.1122e-03, -1.5075e-02, 1.13e-02, -3.0976e-03, 0.0),
    3: (-85.001, -1.5026e-01, 3.361e-01, -4.0317e-01, 2.8168e-01, -1.0684e-01, 1.644e-02, 0.0),
    4: (-61.179, -2.0838e-01, 5.0437e-01, -6.3101e-01, 4.7625e-01, -1.9446e-01, 3.2979e-02, 0.0),
    5: (-23.589, 3.3906e-03, 1.3833e-01, -1.9318e-01, 1.9178e-01, -1.0669e-01, 2.8746e-02, 0.0),
    6: (-1.0011, -5.9126e-02, -5.3748e-02, 1.0206e-01, -9.8054e-02, 4.3631e-02, -4.4546e-03, 0.0),
    7: (-44.562, -5.9451e-02, 1.7446e-02, -7.8978e-02, 1.2259e-01, -9.1665e-02, 3.4472e-02, -4.8569e-03),
    8: (-90.0, 4.3324e-02, -8.205e-02, 5.4507e-02, -2.4008e-02, 5.0433e-03, -3.7451e-04, 0.0),
    9: (-9.6068, -3.3241e-02, 5.4628e-03, -5.1298e-04, -9.4162e-04, 2.8417e-04, -2.2377e-05, 0.0),
    10: (-1.5074, -1.7609e-01, 5.8841e-02, -1.299e-02, 2.1218e-03, -2.3089e-04, 1.4341e-05, -3.8063e-07),
    11: (-1.1856, -1.1436e-01, 3.7276e-02, -9.8546e-03, 1.7534e-03, -1.8742e-04, 1.0723e-05, -2.503e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9052491B2/embodiment-7")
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

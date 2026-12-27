"""US9581789B2/embodiment-9: miniature camera lens, 5 elements, 5.39 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.39 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.398, 0.729, (1.544, 55.9)),  # 1
    (-11.374, -0.034, None),
    (INF, 0.084, None),  # 3: stop
    (-13.137, 0.3, (1.639, 23.5)),
    (2.805, 0.435, None),  # 5
    (61.197, 0.35, (1.639, 23.5)),
    (-9.25, 0.096, None),
    (-25.691, 0.35, (1.544, 55.9)),
    (6.847, 1.205, None),
    (-2.826, 0.471, (1.535, 55.7)),  # 10
    (-12.041, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.494, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.6187, 2.4927e-01, -2.3306e-01, 2.5288e-01, -2.153e-01, 1.0315e-01, -5.3022e-02),
    2: (10.013, -1.9672e-01, 8.1586e-01, -1.7076e+00, 1.7882e+00, -9.9628e-01, 2.3004e-01),
    4: (69.603, -2.3111e-01, 1.2256e+00, -2.7139e+00, 3.3943e+00, -2.2632e+00, 6.5698e-01),
    5: (8.6872, -1.1715e-01, 5.5172e-01, -1.1053e+00, 1.2425e+00, -3.2075e-01, -1.6104e-01),
    6: (-24.36, -1.3244e-01, 2.4396e-01, -6.4785e-01, 1.332e+00, -7.3696e-01, 0.0),
    7: (80.367, -2.8444e-01, 4.1139e-01, -8.6588e-01, 2.0179e+00, -1.1727e+00, 0.0),
    8: (10.918, -3.5567e-01, 4.2007e-01, -1.171e+00, 3.7082e+00, -4.1488e+00, 1.5364e+00),
    9: (-8.3513, -3.7359e-02, 5.5524e-02, -7.1449e-03, 2.425e-01, -3.3161e-01, 1.1961e-01),
    10: (1.3784, -1.0085e-01, 1.139e-01, -1.4142e-01, 1.0234e-01, -3.1498e-02, 3.5206e-03),
    11: (-75.487, -1.1199e-01, 7.4741e-02, -6.3162e-02, 3.0262e-02, -7.5352e-03, 7.8482e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-9")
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

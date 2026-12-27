"""US10627600B2/embodiment-4: miniature camera lens, 7 elements, 3.72 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.72 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.86, 0.455, (1.545, 56.1)),  # 1
    (4.067, 0.144, None),
    (INF, 0.309, None),  # 3: stop
    (-78.951, 0.409, (1.544, 56)),
    (-3.728, 0.03, None),  # 5
    (-100.0, 0.23, (1.669, 19.5)),
    (4.279, 0.165, None),
    (13.816, 0.491, (1.614, 26)),
    (11.516, 0.2, None),
    (-4.101, 0.678, (1.566, 37.4)),  # 10
    (-0.969, 0.03, None),
    (-11.832, 0.35, (1.669, 19.5)),
    (5.4, 0.325, None),
    (1.925, 0.378, (1.614, 26)),
    (0.995, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.12289, 1.9452e-03, 4.5121e-02, -7.966e-02, 7.8005e-02, -2.9564e-02, 0.0, 0.0),
    2: (-0.17357, 6.2243e-03, -7.9051e-03, 1.0876e-02, -1.4904e-02, 0.0, 0.0, 0.0),
    4: (99.0, -5.798e-02, -1.3992e-02, -2.8824e-02, 3.7719e-03, 0.0, 0.0, 0.0),
    5: (-34.109, -1.3235e-01, 4.1737e-02, -1.5017e-01, 1.5458e-01, -5.6156e-02, 0.0, 0.0),
    6: (99.0, -8.9857e-02, 7.0665e-02, -3.2274e-01, 3.2685e-01, -1.3014e-01, 0.0, 0.0),
    7: (-3.4271, -9.088e-02, 1.2419e-01, -2.3732e-01, 2.1223e-01, -9.1107e-02, 1.4866e-02, 0.0),
    8: (65.46, -1.336e-01, 1.2139e-01, -2.2842e-01, 2.3991e-01, -1.1136e-01, 1.9007e-02, 0.0),
    9: (0.56212, -2.0397e-01, 3.7126e-01, -4.4066e-01, 2.4625e-01, -7.2057e-02, 9.4795e-03, 0.0),
    10: (3.029, -3.5373e-01, 8.711e-01, -9.1286e-01, 4.7568e-01, -1.3271e-01, 2.0072e-02, -1.3798e-03),
    11: (-1.6154, 1.397e-01, -2.1006e-01, 2.1537e-01, -1.6348e-01, 7.5968e-02, -1.7995e-02, 1.6704e-03),
    12: (32.334, 3.914e-01, -4.3109e-01, 2.3682e-01, -7.8214e-02, 1.4065e-02, -1.0967e-03, 1.0334e-05),
    13: (-99.0, 2.5115e-01, -3.1383e-01, 1.7443e-01, -6.0013e-02, 1.2618e-02, -1.4463e-03, 6.8492e-05),
    14: (-2.1794, -2.2668e-01, 2.9149e-02, 1.5336e-02, -5.9986e-03, 9.0849e-04, -6.6823e-05, 1.99e-06),
    15: (-3.7719, -1.5299e-01, 5.9206e-02, -1.1599e-02, 1.1259e-03, -3.867e-05, -1.294e-06, 9.2048e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-4")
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

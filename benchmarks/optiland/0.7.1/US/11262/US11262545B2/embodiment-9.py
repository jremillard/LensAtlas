"""US11262545B2/embodiment-9: telephoto lens, 6 elements, 12.09 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 12.09 / 3.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 6.8, (1.517, 64.2)),  # 1
    (INF, 1.2, None),
    (INF, -0.548, None),
    (4.041, 2.157, (1.544, 56)),
    (76.835, 0.035, None),  # 5
    (6.426, 0.356, (1.583, 30.2)),
    (2.353, 0.112, None),
    (4.059, 0.7, (1.544, 56)),
    (-11.419, -0.027, None),
    (INF, 0.079, None),  # 10: stop
    (13.084, 1.058, (1.583, 30.2)),
    (2.221, 0.278, None),
    (64.839, 0.961, (1.679, 18.4)),
    (-16.336, 0.142, None),
    (2.725, 0.395, (1.614, 26)),  # 15
    (3.161, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 5.653, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (1.1976, -2.2756e-03, -2.4167e-04, -1.0344e-05, 5.2751e-06, -1.4023e-06, 0.0, 0.0),
    5: (10.0, 9.1717e-03, -1.9156e-03, 1.1728e-03, -3.896e-04, 2.1439e-05, 0.0, 0.0),
    6: (9.8016, -3.6481e-02, 1.8393e-02, -8.0153e-03, 1.51e-03, -1.5701e-04, 0.0, 0.0),
    7: (0.57415, -5.5584e-02, 2.7666e-02, -1.3996e-02, 2.7544e-03, -3.4812e-04, 0.0, 0.0),
    8: (0.0, 1.2503e-02, -2.2218e-03, 5.7148e-05, 3.4151e-05, -1.1351e-04, 0.0, 0.0),
    9: (0.0, -7.142e-03, -1.7364e-03, 7.4e-04, 4.8608e-04, -1.6206e-04, 0.0, 0.0),
    11: (-1.0, -4.937e-02, 1.0094e-02, 7.8516e-04, -2.9692e-04, 1.8899e-05, 0.0, 0.0),
    12: (-2.6674, 1.7393e-02, -1.6967e-02, 1.3482e-02, -4.5864e-03, 6.6567e-04, 0.0, 0.0),
    13: (90.0, 1.0002e-01, -5.6506e-02, 3.5304e-02, -1.5296e-02, 3.3691e-03, -2.8133e-04, 0.0),
    14: (-1.0, 6.7777e-02, -5.1802e-02, 5.4264e-02, -2.7463e-02, 5.7346e-03, -3.1979e-04, 0.0),
    15: (-9.9774, -1.0389e-02, -5.7016e-02, 6.1382e-02, -3.0489e-02, 6.2473e-03, -2.4162e-04, -6.3592e-05),
    16: (-15.333, -3.4803e-02, -1.6464e-02, 1.5985e-02, -4.4964e-03, -1.7956e-03, 1.1924e-03, -1.8856e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 11, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-9")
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

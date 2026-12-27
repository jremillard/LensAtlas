"""US8842375B1/embodiment-9: miniature camera lens, 5 elements, 3.9 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.21, None),  # 1: stop
    (1.485, 0.479, (1.544, 55.9)),
    (3.279, 0.299, None),
    (2.929, 0.244, (1.65, 21.4)),
    (1.925, 0.231, None),  # 5
    (-100.0, 0.504, (1.53, 55.8)),
    (-1.989, 0.308, None),
    (-0.842, 0.347, (1.65, 21.4)),
    (-1.239, 0.086, None),
    (1.511, 0.759, (1.535, 55.7)),  # 10
    (1.446, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.747, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0704, 1.3155e-01, -4.8704e-03, 2.0595e-02, -1.9156e-02, 7.1301e-02, -4.4187e-02, 0.0),
    3: (-1.7292, -1.5108e-02, -1.3431e-02, 1.3072e-01, -3.1193e-01, 3.3663e-01, -1.5745e-01, 0.0),
    4: (-28.343, -1.0326e-01, -1.5879e-01, -2.2871e-02, 2.2353e-01, -2.7839e-01, 6.1069e-02, 0.0),
    5: (2.3034, -2.3377e-01, 9.9852e-02, -3.3654e-01, 5.3987e-01, -4.657e-01, 1.4141e-01, 0.0),
    6: (-1.0, -3.4194e-02, -3.4206e-03, 1.2637e-01, -1.1683e-01, 4.1339e-02, -1.1989e-02, 0.0),
    7: (-4.6367, -1.0532e-01, -1.4602e-01, 4.2634e-01, -2.3166e-01, 3.2435e-02, 1.3579e-03, 0.0),
    8: (-3.6086, -1.788e-02, -6.2089e-01, 1.5228e+00, -1.3455e+00, 5.4989e-01, -8.8708e-02, 0.0),
    9: (-7.7992, -3.5722e-01, 3.1716e-01, -1.4428e-01, 8.6303e-02, -3.6078e-02, 5.3696e-03, 0.0),
    10: (-2.9213, -4.0855e-01, 2.7596e-01, -1.505e-01, 5.3101e-02, -9.0904e-03, 4.9514e-04, 1.5456e-05),
    11: (-0.61262, -2.7367e-01, 1.1584e-01, -4.3183e-02, 1.0623e-02, -1.6834e-03, 1.5562e-04, -7.0435e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-9")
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

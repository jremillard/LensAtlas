"""US8896936B2/embodiment-6: miniature camera lens, 5 elements, 3.66 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (1.553, 0.322, (1.544, 55.9)),
    (3.987, 0.045, None),
    (1.122, 0.24, (1.64, 23.3)),
    (0.753, 0.176, None),  # 5
    (2.071, 0.323, (1.544, 55.9)),
    (-16.705, 0.594, None),
    (-0.582, 0.214, (1.64, 23.3)),
    (-0.654, 0.045, None),
    (-45.141, 0.8, (1.535, 55.7)),  # 10
    (-20.024, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.145, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.64413, 9.4633e-02, -4.2195e-02, 5.1439e-02, 3.182e-01, -1.5902e-01, -1.4613e-01, 0.0),
    3: (2.8391, 1.8674e-03, 6.1278e-01, -8.098e-01, 3.1658e-01, 1.8264e-01, 2.9087e-01, 0.0),
    4: (-6.9372, -7.6912e-02, 2.0998e-01, -4.3335e-01, 7.9145e-02, -1.552e-02, 3.1086e-02, 0.0),
    5: (-2.7465, -1.5593e-01, 3.933e-01, -1.0353e+00, 5.1197e-01, -3.5264e-02, -1.1087e-01, 0.0),
    6: (-0.3768, 4.7962e-02, 1.2942e-01, 1.9433e-02, -3.0705e-01, -3.944e-01, 4.0173e-01, -7.6075e-02),
    7: (-20.581, 5.1526e-02, 1.8102e-01, 1.2847e-01, -1.6603e-01, 2.6911e-01, -1.9841e-02, 0.0),
    8: (-0.89317, 4.8478e-02, 5.1511e-01, 3.6857e-01, -4.7934e-01, 1.9676e-02, 2.1918e-02, -7.098e-03),
    9: (-0.84628, 1.078e-01, 2.1666e-01, 2.2297e-01, 1.0603e-01, -1.0014e-01, -1.9475e-01, 7.0503e-02),
    10: (-1.0, -8.2138e-02, -1.1729e-02, -1.6307e-02, 1.0255e-02, 1.0563e-02, 3.1423e-03, -3.9784e-03),
    11: (-1.0, -1.1592e-01, 4.7214e-02, -2.6052e-02, 3.9045e-03, 8.3109e-04, -3.0603e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8896936B2/embodiment-6")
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

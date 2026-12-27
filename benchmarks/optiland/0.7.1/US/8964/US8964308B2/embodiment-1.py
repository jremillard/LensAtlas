"""US8964308B2/embodiment-1: miniature camera lens, 5 elements, 3.75 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (2.676, 0.978, (1.544, 55.9)),
    (-2.489, 0.03, None),
    (3.673, 0.23, (1.64, 23.3)),
    (1.492, 0.513, None),  # 5
    (-8.108, 0.448, (1.544, 55.9)),
    (-2.49, 0.274, None),
    (-0.78, 0.28, (1.64, 23.3)),
    (-1.091, 0.03, None),
    (1.693, 1.189, (1.544, 55.9)),  # 10
    (1.506, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.282, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.88499, -2.2371e-02, -1.636e-02, -1.6308e-02, -2.2612e-02, 6.9756e-02, -6.004e-02, 0.0),
    3: (-10.972, -9.2013e-02, 8.5053e-02, -8.6067e-02, -9.4672e-03, 2.658e-02, -7.2912e-03, 0.0),
    4: (-57.952, -9.0862e-02, 1.2694e-01, 6.0829e-03, -1.2404e-01, 4.993e-02, 4.0711e-03, 0.0),
    5: (-7.7154, -1.5577e-02, 1.0531e-02, 1.6045e-01, -2.5789e-01, 1.6011e-01, -4.3749e-02, 0.0),
    6: (-57.732, -7.8776e-02, -5.0649e-02, 1.0507e-02, 1.4442e-02, 1.4734e-02, 6.0069e-02, -4.7295e-02),
    7: (2.295, -2.4758e-02, -3.0977e-02, 2.2024e-02, 3.0814e-02, -3.0867e-03, -7.1167e-05, -8.1514e-04),
    8: (-4.2357, -5.9661e-02, -1.6763e-02, 1.207e-01, -4.8537e-02, -7.4333e-03, 2.8314e-03, 8.2295e-04),
    9: (-0.73216, 1.4377e-01, -4.1937e-02, 2.1059e-02, 9.605e-03, -3.2027e-03, -2.6044e-03, 7.8235e-04),
    10: (-21.261, -1.2594e-01, 6.6312e-02, -4.1291e-02, 2.1031e-02, -5.8885e-03, 8.2423e-04, -4.607e-05),
    11: (-6.4122, -4.7792e-02, 1.9783e-02, -8.1064e-03, 2.2573e-03, -3.9239e-04, 3.7206e-05, -1.4456e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-1")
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

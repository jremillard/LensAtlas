"""US10379322B2/embodiment-1: miniature camera lens, 5 elements, 8.56 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.56 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.698, 0.625, (1.511, 56.8)),  # 1
    (16.378, 0.123, None),
    (INF, 0.223, None),  # 3: stop
    (-3.936, 0.267, (1.582, 30.2)),
    (2.843, 0.305, None),  # 5
    (INF, 0.109, None),
    (2.471, 0.998, (1.582, 30.2)),
    (25.512, 0.04, None),
    (6.043, 0.669, (1.544, 56)),
    (-2.98, 0.04, None),  # 10
    (9.837, 0.586, (1.566, 37.4)),
    (1.839, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.71, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.68674, -5.1051e-04, 4.1743e-03, -4.6314e-03, 5.7883e-04, -1.984e-04, 0.0, 0.0),
    2: (-56.95, 1.0488e-02, -4.2618e-03, 1.6658e-03, -1.6959e-03, 1.3562e-04, 0.0, 0.0),
    4: (-30.105, -1.1315e-01, 1.414e-01, -8.1689e-02, 2.6897e-02, -4.6262e-03, 2.5941e-04, 0.0),
    5: (-8.8732, -1.2901e-01, 1.2823e-01, -5.2762e-02, 6.241e-03, 2.7953e-03, -1.1153e-03, 1.0443e-04),
    7: (-3.0599, -5.0104e-02, -2.5609e-03, 2.6136e-02, -1.5201e-02, 4.3035e-03, -5.435e-04, 7.0862e-06),
    8: (38.161, 3.4428e-02, -1.1559e-01, 1.2665e-01, -6.8049e-02, 2.0835e-02, -3.195e-03, 1.4868e-04),
    9: (-97.706, 7.7614e-02, -1.5216e-01, 1.414e-01, -6.7211e-02, 1.7309e-02, -2.3674e-03, 1.3526e-04),
    10: (-26.316, 9.1962e-03, -7.5189e-02, 1.0325e-01, -6.326e-02, 1.9905e-02, -3.2014e-03, 2.2127e-04),
    11: (19.811, 5.3249e-02, -1.7085e-01, 2.2452e-01, -1.5572e-01, 5.9324e-02, -1.1654e-02, 9.241e-04),
    12: (-9.8748, 9.4626e-02, -1.4222e-01, 1.5136e-01, -1.0367e-01, 4.2269e-02, -9.2229e-03, 8.2864e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-1")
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

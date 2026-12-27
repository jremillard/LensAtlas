"""US9488807B2/embodiment-6: miniature camera lens, 5 elements, 5.31 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.31 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1: stop
    (2.527, 1.731, (1.537, 55.9)),
    (4.74, 0.432, None),
    (2.13, 0.391, (1.62, 23.5)),
    (2.218, 0.464, None),  # 5
    (30.37, 0.895, (1.527, 55.7)),
    (6.032, 0.078, None),
    (3.904, 0.994, (1.527, 55.7)),
    (-1.988, 0.265, None),
    (-3.234, 0.35, (1.527, 55.7)),  # 10
    (2.417, 0.5, None),
    (INF, 0.4, (1.51, 64.2)),
    (INF, 0.351, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2616, 2.1288e-02, -6.2605e-04, -1.3207e-03, 8.7225e-04, -2.7538e-04, 4.4241e-05, -3.1258e-06),
    3: (2.3877, -2.5826e-02, 3.1814e-04, 4.3742e-04, -6.6642e-04, 2.3686e-04, -3.7273e-05, 2.1967e-06),
    4: (-4.621, 8.9361e-03, -1.0458e-02, -1.2583e-02, 4.5993e-03, 3.4915e-04, -2.4446e-04, 1.8305e-05),
    5: (-4.8931, 3.5778e-02, -2.2713e-02, 5.2373e-03, -9.7631e-03, 8.7511e-03, -3.0185e-03, 3.9506e-04),
    6: (-90.0, -6.4857e-03, -1.2116e-02, 3.6923e-02, -3.5593e-02, 1.8411e-02, -5.0826e-03, 5.793e-04),
    7: (10.015, -6.0223e-02, -1.0609e-02, -7.7909e-03, 1.2615e-02, -5.4888e-03, 1.0475e-03, -8.329e-05),
    8: (-79.487, 1.0593e-01, -1.5454e-01, 1.2604e-01, -8.0782e-02, 3.26e-02, -7.2817e-03, 6.7758e-04),
    9: (-16.385, 1.8302e-03, 5.7251e-02, -4.7779e-02, 1.7779e-02, -3.6926e-03, 4.1566e-04, -1.9508e-05),
    10: (-82.048, -7.8955e-02, 2.6397e-02, -4.0048e-03, 3.0647e-04, -2.4941e-05, 5.4479e-06, -4.382e-07),
    11: (-0.27271, -1.3075e-01, 4.3029e-02, -1.1527e-02, 1.9148e-03, -1.8179e-04, 8.3117e-06, -1.3315e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-6")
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

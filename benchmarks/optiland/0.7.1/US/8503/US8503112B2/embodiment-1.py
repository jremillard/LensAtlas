"""US8503112B2/embodiment-1: miniature camera lens, 4 elements, 4.47 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.47 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.14, 0.48, (1.544, 55.9)),  # 1
    (12.7315, 0.094, None),
    (INF, 0.861, None),  # 3: stop
    (-12.3159, 0.316, (1.634, 23.8)),
    (8.1014, 0.116, None),  # 5
    (-12.2633, 2.569, (1.544, 55.9)),
    (-1.33505, 0.05, None),
    (1.62257, 0.567, (1.634, 23.8)),
    (0.8897, 1.5, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.581, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.4871e-03, -9.80627e-03, 9.3118e-03, -5.89893e-03, -5.43886e-04, 0.0, 0.0),
    2: (-1.0, -9.98324e-03, 4.27351e-05, -7.09857e-03, -2.0785e-03, 3.67027e-04, 0.0, 0.0),
    4: (67.1951, -1.05208e-01, 3.36187e-02, -3.52031e-02, 9.64841e-03, -3.55448e-03, 0.0, 0.0),
    5: (-1.0, -4.74927e-02, 9.5319e-03, -4.08372e-03, 7.07567e-04, 4.24536e-05, 0.0, 0.0),
    6: (-27.966, 4.16296e-02, -4.74606e-02, 3.32569e-02, -1.51015e-02, 4.23363e-03, -6.4491e-04, 4.05683e-05),
    7: (-2.70892, -2.91444e-02, 1.09821e-03, 1.57329e-04, -1.03848e-04, 8.22774e-06, 1.06707e-06, 0.0),
    8: (-4.12036, -1.63869e-02, 1.69468e-05, 3.46749e-04, -1.47312e-05, -9.78471e-06, 1.53664e-06, -7.28658e-08),
    9: (-2.78753, -2.23027e-02, 2.59541e-03, 8.17635e-05, -8.82992e-05, 1.3817e-05, -9.84428e-07, 2.71978e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8503112B2/embodiment-1")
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

"""US8649112B2/embodiment-4: miniature camera lens, 5 elements, 4.78 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.78 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.272, None),  # 1: stop
    (1.36414, 0.774, (1.544, 55.9)),
    (18.5716, 0.07, None),
    (-4.2322, 0.278, (1.64, 23.3)),
    (7.3178, 0.295, None),  # 5
    (2.89263, 0.269, (1.64, 23.3)),
    (5.0429, 0.563, None),
    (-0.62703, 0.25, (1.544, 55.9)),
    (-0.88497, 0.05, None),
    (5.5428, 1.0, (1.53, 55.8)),  # 10
    (-93.1532, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.934, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0377681, -9.07342e-03, -2.85062e-02, 3.88389e-03, -1.18224e-02, -5.08203e-02, 0.0, 0.0),
    3: (0.0, -7.69384e-02, -2.16233e-02, -3.13744e-02, -2.02184e-02, 3.89107e-03, 0.0, 0.0),
    4: (-1.0, 9.34604e-02, 6.00407e-02, 1.05108e-02, -6.98909e-02, 4.0442e-02, 0.0, 0.0),
    5: (-38.3556, 1.00413e-01, 2.34587e-01, -2.12425e-01, 2.68507e-01, 6.04582e-02, 0.0, 0.0),
    6: (-7.9606, -1.63571e-01, -1.05446e-01, -2.96875e-02, -1.36952e-02, -3.2954e-02, 2.24195e-03, -7.25213e-04),
    7: (-37.2155, -7.8346e-02, -8.09147e-02, -5.84695e-03, 1.34653e-02, 3.08492e-02, 0.0, 0.0),
    8: (-1.30673, 2.85795e-01, -8.37819e-02, -1.99879e-02, 1.52627e-02, 4.13375e-03, 0.0, 0.0),
    9: (-1.32937, 1.63171e-01, -6.76477e-03, -1.01206e-02, -5.9958e-03, 1.41318e-03, 0.0, 0.0),
    10: (-90.1962, -8.51898e-02, 9.97623e-03, -1.42321e-03, 2.77125e-04, 9.56106e-06, 0.0, 0.0),
    11: (0.0, -3.86267e-02, -1.72396e-03, -3.99538e-04, 2.37944e-04, -3.50921e-05, -5.58646e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649112B2/embodiment-4")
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

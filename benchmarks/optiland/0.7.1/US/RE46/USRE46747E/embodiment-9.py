"""USRE46747E/embodiment-9: miniature camera lens, 5 elements, 2.38 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.38 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.91019, 0.392, (1.544, 55.9)),  # 1
    (11.3137, 0.016, None),
    (INF, 0.068, None),  # 3: stop
    (-33.1345, 0.23, (1.65, 21.4)),
    (2.46965, 0.147, None),  # 5
    (2.31455, 0.266, (1.544, 55.9)),
    (4.1607, 0.268, None),
    (-1.75514, 0.308, (1.65, 21.4)),
    (-2.39023, 0.03, None),
    (1.25593, 0.562, (1.544, 55.9)),  # 10
    (0.87695, 0.3, None),
    (INF, 0.1, (1.516, 64.1)),
    (INF, 0.144, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.337216, -3.62588e-02, -1.51795e-02, -8.63759e-01, -4.00602e-01, -2.54805e+00, 6.59349e-01, 0.0),
    2: (-407.406, -3.94009e-01, 6.52326e-01, -1.62143e+00, 1.1239e+00, -4.24483e-01, -1.61831e-01, -3.70003e+00),
    4: (0.0, -3.32289e-01, 2.37826e+00, -1.78763e+00, -2.1938e+00, -4.21844e-01, 2.70834e-01, 0.0),
    5: (-4.79097, -1.34179e-01, 2.46088e+00, -1.32037e+00, 2.1561e+00, -1.72995e-01, 1.92075e-01, 0.0),
    6: (-29.143, -3.65687e-01, -1.04338e-01, 7.47909e-01, -1.82371e+00, -3.03682e+00, 5.86777e+00, 0.0),
    7: (-28.8995, -1.86869e-01, -5.11383e-01, 8.66303e-01, -5.16631e-01, -8.70992e-02, -6.63679e-01, 0.0),
    8: (-37.7337, 1.0472e-01, -1.39831e+00, 1.57904e+00, -1.45564e+00, 1.45266e-01, 2.30884e-01, 7.68932e-01),
    9: (0.987418, 2.2986e-01, -5.76255e-01, 9.49921e-02, 3.75014e-01, -1.00134e-01, -3.12969e-01, 1.88572e-01),
    10: (-20.1461, -3.5714e-01, 2.08575e-01, -5.40809e-02, 1.86384e-03, 8.92986e-04, -1.54282e-03, 1.46481e-03),
    11: (-7.79639, -1.65451e-01, 9.20261e-02, -4.21111e-02, 9.48995e-03, -3.25113e-03, 7.90432e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-9")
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

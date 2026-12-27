"""US8570667B2/table-16: miniature camera lens, 3 elements, 4.24 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (-31.1868, 1.501, (1.544, 55.9)),
    (-1.59952, 0.912, None),
    (-0.50644, 0.375, (1.65, 21.4)),
    (-1.00725, 0.091, None),  # 5
    (2.29113, 1.188, (1.535, 56.3)),
    (-4.9891, 1.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.458, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -5.51006e-02, 8.51228e-02, -3.80836e-01, 9.9066e-01, -1.79781e+00, 1.39897e+00, 0.0),
    3: (-0.784675, -2.11054e-02, 2.08105e-03, -5.36799e-03, -8.8522e-03, 5.3488e-02, -5.96796e-02, 1.90549e-02),
    4: (-1.72288, -3.94183e-02, 3.30362e-02, 1.15165e-02, -6.76899e-03, -4.09736e-03, -6.18774e-06, 0.0),
    5: (-2.91791, -2.05621e-02, 1.04038e-02, -3.81563e-03, 3.97959e-04, 2.16682e-04, -1.75522e-04, 0.0),
    6: (-14.4191, 1.06597e-02, -1.3082e-03, -3.05861e-04, -1.87208e-04, 1.47549e-05, -4.23196e-07, 0.0),
    7: (0.0, 4.60264e-02, -3.47428e-03, -4.00153e-04, -2.18625e-04, 5.70965e-05, -3.21434e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-16")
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

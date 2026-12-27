"""US10215955B2/embodiment-2: wide-angle lens, 5 elements, 2.8 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.563, 0.35, (1.545, 56.1)),  # 1
    (3.607, 0.05, None),
    (INF, 0.226, None),  # 3: stop
    (-4.762, 0.451, (1.544, 56)),
    (-1.328, 0.05, None),  # 5
    (-4.47, 0.25, (1.671, 19.5)),
    (15.249, 0.357, None),
    (-1.272, 0.902, (1.559, 40.4)),
    (-0.526, 0.035, None),
    (4.142, 0.409, (1.607, 26.6)),  # 10
    (0.595, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.2056, -8.7848e-02, 8.1522e-02, -8.1568e-01, 1.4154e+00, -1.6167e+00, 0.0, 0.0),
    2: (-41.281, 8.9206e-02, -3.9086e-01, 6.9179e-01, -2.4861e+00, 2.5548e+00, -6.0195e-01, 0.0),
    4: (16.945, -9.5062e-02, -3.6127e-01, -1.5223e+00, 1.3377e+01, -5.5904e+01, 8.9817e+01, -4.9761e+01),
    5: (-5.0, -3.477e-01, -8.8415e-01, 7.6881e+00, -3.6162e+01, 8.6153e+01, -1.0542e+02, 5.2638e+01),
    6: (-66.013, -5.3902e-01, 4.3791e-01, -7.5301e-01, -1.4769e+00, 4.3285e+00, -2.4649e+00, 0.0),
    7: (-1.0, -3.5204e-01, 3.9203e-01, -7.1113e-01, 7.5602e-01, -3.4397e-01, 6.6407e-02, 0.0),
    8: (-1.4317, -2.4813e-01, 5.4004e-01, -1.4327e+00, 2.5088e+00, -2.2216e+00, 9.8525e-01, -1.7597e-01),
    9: (-3.4669, -4.2148e-01, 6.3465e-01, -8.4191e-01, 6.6496e-01, -2.5745e-01, 3.8461e-02, 0.0),
    10: (1.2123, 2.5046e-02, -1.078e-01, 6.1203e-02, -1.7362e-02, 2.1858e-03, -7.9037e-05, 0.0),
    11: (-6.3072, 2.185e-03, -3.787e-02, 2.1651e-02, -6.6967e-03, 1.1938e-03, -1.162e-04, 4.761e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215955B2/embodiment-2")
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

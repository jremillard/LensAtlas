"""US9625680B2/embodiment-6: wide-angle lens, 5 elements, 2.79 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.79 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.865, 0.361, (1.544, 55.9)),  # 1
    (4.252, 0.041, None),
    (INF, 0.28, None),  # 3: stop
    (6.095, 0.427, (1.544, 55.9)),
    (-3.825, 0.226, None),  # 5
    (-0.851, 0.51, (1.544, 55.9)),
    (-1.16, 0.04, None),
    (-96.971, 0.347, (1.645, 22.5)),
    (7.371, 0.05, None),
    (1.02, 0.59, (1.544, 55.9)),  # 10
    (1.291, 0.9, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.4327, -6.4729e-03, -7.6849e-01, 4.1214e+00, -1.425e+01, 2.64e+01, -2.5311e+01, 9.452e+00),
    2: (23.918, -2.0079e-01, 5.9045e-01, -8.0778e+00, 4.4864e+01, -1.4252e+02, 2.365e+02, -1.594e+02),
    4: (-6.7446, -1.1745e-01, -9.7991e-01, 4.0377e+00, -1.358e+01, 1.3687e+01, -6.3285e-01, 0.0),
    5: (-16.494, 5.0799e-02, -1.9397e+00, 7.9938e+00, -2.1637e+01, 3.4038e+01, -2.9297e+01, 1.0828e+01),
    6: (-6.4377, -5.7808e-01, -2.444e-02, 1.9369e+00, 1.1187e+00, -7.6573e+00, 7.6666e+00, -2.5264e+00),
    7: (-0.39335, -2.9817e+00, 1.3907e+01, -3.6758e+01, 5.817e+01, -5.2209e+01, 2.455e+01, -4.7278e+00),
    8: (-1.0, -3.4281e+00, 1.1871e+01, -2.4219e+01, 2.8737e+01, -1.9417e+01, 7.0064e+00, -1.0652e+00),
    9: (4.9455, -1.2736e+00, 2.7938e+00, -3.8249e+00, 3.0796e+00, -1.4112e+00, 3.4434e-01, -3.5049e-02),
    10: (-12.299, 1.928e-01, -2.0731e-01, 9.9219e-02, -2.555e-02, 3.4129e-03, -1.8644e-04, 0.0),
    11: (-4.9945, 7.4693e-02, -7.9222e-02, 3.1971e-02, -6.6789e-03, 7.0477e-04, -2.9974e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-6")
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

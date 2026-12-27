"""US11754806B2/example-7: miniature camera lens, 8 elements, 7.63 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.63 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.141, 0.3, (1.6707, 19.2)),  # 1
    (3.304, 0.31, None),
    (INF, -0.28, None),  # 3: stop
    (2.283, 0.659, (1.5445, 56.4)),
    (1.808, 0.042, None),  # 5
    (1.627, 0.962, (1.5445, 56.4)),
    (35.785, 0.047, None),
    (5.31, 0.731, (1.6707, 19.2)),
    (5.441, 1.001, None),
    (-3.391, 0.369, (1.6503, 21.5)),  # 10
    (-5.853, 0.064, None),
    (-3.986, 0.288, (1.5348, 55.7)),
    (-4.415, 0.244, None),
    (-2.218, 0.318, (1.6707, 19.2)),
    (-2.426, 0.029, None),  # 15
    (3.708, 0.365, (1.5348, 55.7)),
    (2.547, 1.114, None),
    (INF, 0.133, (1.5168, 64.2)),
    (INF, 1.078, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -4.866e-02, -2.287e-02, 2.221e-02, -1.513e-02, 9.169e-03, -2.533e-03, -5.117e-04, 4.579e-04, -7.308e-05),
    2: (0.0, -6.491e-02, -2.289e-02, 2.881e-02, -1.75e-02, 8.839e-03, -3.698e-03, 2.158e-03, -1.315e-03, 3.213e-04),
    4: (-4.306, 2.155e-02, -5.422e-03, 4.214e-02, -7.812e-02, 7.626e-02, -3.95e-02, 8.93e-03, 4.169e-06, -2.574e-04),
    5: (-0.7585, -1.631e-01, 1.212e-01, -5.941e-02, 1.248e-02, 5.194e-03, -1.227e-02, 4.144e-03, -2.146e-03, 1.252e-03),
    6: (-3.582, -3.96e-02, 3.588e-02, 2.424e-02, -6.69e-02, 6.096e-02, -3.242e-02, 5.122e-03, -3.164e-03, 2.282e-03),
    7: (0.0, -1.157e-02, -4.211e-03, 9.119e-02, -1.181e-01, 8.912e-02, -7.374e-02, 7.522e-03, 2.218e-02, -2.673e-03),
    8: (-1.796, -5.078e-02, -1.834e-02, 1.077e-01, -1.116e-01, 4.17e-02, -3.032e-02, 1.511e-02, 3.614e-03, 1.903e-03),
    9: (-22.35, -1.14e-02, 1.022e-03, -3.249e-02, 1.12e-01, -1.541e-01, 8.367e-02, -1.677e-03, -1.213e-02, 4.636e-03),
    10: (0.0, -1.776e-01, 4.056e-01, -9.533e-01, 1.232e+00, -9.789e-01, 4.957e-01, -1.774e-01, 4.072e-02, -1.509e-03),
    11: (0.0, -5.988e-01, 1.51e+00, -2.348e+00, 2.175e+00, -1.332e+00, 5.639e-01, -1.554e-01, 2.311e-02, -1.608e-03),
    12: (0.0, -7.081e-01, 1.778e+00, -2.482e+00, 2.058e+00, -1.127e+00, 4.379e-01, -1.103e-01, 1.456e-02, -1.336e-03),
    13: (0.0, -3.034e-02, -1.579e-01, 3.414e-01, -3.95e-01, 2.864e-01, -1.345e-01, 3.952e-02, -6.133e-03, 2.778e-04),
    14: (0.0, 3.206e-01, -6.444e-01, 6.422e-01, -4.261e-01, 1.959e-01, -5.822e-02, 1.06e-02, -1.41e-03, 8.495e-05),
    15: (0.0, 3.095e-01, -4.679e-01, 3.675e-01, -1.823e-01, 6.277e-02, -1.475e-02, 2.142e-03, -1.963e-04, 1.425e-05),
    16: (2.945, -1.303e-01, -1.295e-02, 1.716e-02, -2.427e-03, -1.063e-03, 1.841e-04, -1.224e-05, -3.498e-07, 2.373e-06),
    17: (-29.0, -6.242e-02, 3.815e-03, 5.366e-03, -3.376e-03, 8.768e-04, -1.162e-04, 6.223e-06, -1.41e-06, 3.263e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11754806B2/example-7")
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

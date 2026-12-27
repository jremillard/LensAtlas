"""US11774713B2/example-1: miniature camera lens, 9 elements, 5.95 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.95 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.532, 0.863, (1.5443, 55.9)),  # 1: stop
    (30.618, 0.056, None),
    (5.41, 0.295, (1.6707, 19.2)),
    (3.223, 0.188, None),
    (4.712, 0.257, (1.6707, 19.2)),  # 5
    (4.308, 0.369, None),
    (27.584, 0.309, (1.5443, 55.9)),
    (18.022, 0.045, None),
    (24.603, 0.424, (1.5443, 55.9)),
    (-15.273, 0.462, None),  # 10
    (-25.919, 0.415, (1.5443, 55.9)),
    (-8.652, 0.087, None),
    (-3.115, 0.252, (1.6707, 19.2)),
    (-2.981, 0.035, None),
    (6.408, 0.485, (1.5443, 55.9)),  # 15
    (5.594, 0.461, None),
    (12.45, 1.173, (1.5443, 55.9)),
    (2.714, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.598, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2051, -1.05e-03, -6.103e-04, 5.722e-04, -5.792e-04, 1.961e-04, -1.425e-05, -8.531e-06),
    2: (0.0, -1.804e-02, 2.223e-02, -1.431e-02, 4.937e-03, -7.503e-04, -4.181e-05, 1.581e-05),
    3: (-16.93, -2.269e-02, 2.359e-02, -1.348e-02, 4.925e-03, -9.316e-04, 1.795e-04, -3.256e-05),
    4: (-11.31, 2.194e-02, -1.451e-02, 1.141e-02, -5.387e-03, 2.17e-03, -3.509e-04, 1.539e-04),
    5: (0.0, -5.385e-03, -2.306e-03, 7.087e-04, 4.726e-04, 1.754e-04, 1.335e-04, -1.262e-06),
    6: (0.0, -6.002e-03, 5.102e-04, 9.55e-04, 4.312e-04, 1.754e-04, 3.577e-05, -2.231e-05),
    7: (0.0, -1.8e-02, -1.104e-02, 3.06e-04, -1.236e-04, 4.206e-04, 1.427e-04, -1.613e-05),
    8: (0.0, -1.114e-02, -1.188e-02, -1.197e-03, 2.791e-04, 2.023e-04, 8.89e-05, -6.967e-05),
    9: (0.0, -1.748e-02, -2.532e-03, 1.605e-03, 1.276e-04, 6.028e-05, 6.253e-07, -2.855e-05),
    10: (0.0, -3.805e-02, 1.135e-05, 1.456e-03, 4.974e-04, 5.227e-05, -4.451e-05, -1.735e-07),
    11: (0.0, -4.647e-02, -8.387e-04, -2.332e-03, 1.905e-05, 3.036e-04, 3.389e-05, -1.912e-05),
    12: (0.0, -5.786e-02, 1.052e-02, -2.298e-03, -1.31e-03, 1.129e-03, -2.674e-04, 2.13e-05),
    13: (0.7198, -1.054e-02, 2.108e-02, -1.223e-02, 4.153e-03, -6.812e-04, 2.921e-05, 2.371e-06),
    14: (-2.852, -1.54e-02, 1.585e-02, -8.529e-03, 2.351e-03, -3.055e-04, 1.683e-05, -4.687e-07),
    15: (0.0, -2.063e-02, -1.792e-04, -1.211e-03, 3.083e-04, -5.714e-05, 5.461e-06, -3.046e-07),
    16: (0.0, -1.39e-02, -1.982e-04, -5.116e-04, 1.114e-04, -8.248e-06, -3.281e-08, 2.512e-08),
    17: (0.0, -7.033e-02, 1.519e-02, -1.783e-03, 1.448e-04, -8.452e-06, 3.143e-07, -5.414e-09),
    18: (-3.287, -4.682e-02, 1.15e-02, -2.088e-03, 2.373e-04, -1.594e-05, 5.789e-07, -8.73e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774713B2/example-1")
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

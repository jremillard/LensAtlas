"""US11493735B2/example-15: miniature camera lens, 9 elements, 5.55 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.55 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.696, 0.693, (1.5443, 55.9)),  # 1
    (34.244, 0.063, None),  # 2: stop
    (4.416, 0.407, (1.6707, 19.2)),
    (2.642, 0.437, None),
    (10.981, 0.508, (1.5443, 55.9)),  # 5
    (-14.259, 0.063, None),
    (-21.599, 0.318, (1.5443, 55.9)),
    (-32.995, 0.113, None),
    (-20.954, 0.294, (1.5443, 55.9)),
    (-33.268, 0.1, None),  # 10
    (-20.155, 0.297, (1.5443, 55.9)),
    (-27.507, 0.113, None),
    (-3.617, 0.316, (1.6707, 19.2)),
    (-4.231, 0.033, None),
    (5.273, 1.049, (1.5443, 55.9)),  # 15
    (-14.265, 0.553, None),
    (18.188, 0.707, (1.5443, 55.9)),
    (2.146, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.567, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.02946, -1.081e-04, -2.089e-03, 1.633e-03, -1.14e-03, 3.687e-04, 2.653e-05, -3.181e-05),
    2: (0.0, -1.836e-02, 2.889e-02, -1.867e-02, 6.893e-03, -1.153e-03, -8.042e-05, 2.386e-05),
    3: (-5.839, -2.944e-02, 3.656e-02, -1.963e-02, 6.907e-03, -1.037e-03, -3.149e-04, 8.781e-05),
    4: (-9.739, 3.776e-02, -2.022e-02, 1.706e-02, -7.333e-03, 2.363e-03, -8.803e-04, 2.138e-04),
    5: (-83.79, -6.595e-03, -6.251e-03, 2.105e-04, -1.275e-03, 4.054e-04, 4.298e-04, -6.797e-05),
    6: (0.0, -1.85e-02, -1.491e-02, -2.563e-03, 6.286e-04, 6.402e-04, 1.196e-04, -4.522e-05),
    7: (0.0, -1.581e-02, -1.349e-02, -2.195e-04, 1.597e-04, 9.358e-05, 7.877e-05, -3.446e-05),
    8: (0.0, -7.613e-03, -1.132e-02, -1.15e-03, 5.636e-04, 2.709e-05, -1.227e-04, -6.62e-06),
    9: (0.0, -8.291e-03, -1.842e-02, -4.842e-05, 2.475e-04, 1.03e-04, 6.22e-05, -2.555e-05),
    10: (0.0, -3.222e-02, -1.219e-02, -1.586e-03, 7.817e-04, -4.095e-05, -9.3e-06, 2.92e-05),
    11: (0.0, -4.148e-02, -7.122e-03, 6.936e-04, 2.49e-04, 6.521e-05, 2.794e-05, -6.148e-06),
    12: (181.1, -4.095e-02, 1.348e-04, 6.36e-04, 4e-04, 2.425e-05, -7.898e-06, -4.076e-06),
    13: (1.521, -2.979e-03, 2.355e-02, -1.607e-02, 5.783e-03, -1.044e-03, 7.129e-05, 1.695e-06),
    14: (-10.06, -2.331e-02, 2.268e-02, -1.176e-02, 3.389e-03, -5.138e-04, 3.122e-05, 5.201e-07),
    15: (0.5888, -9.226e-03, -1.858e-03, -1.961e-03, 5.764e-04, -1.141e-04, 1.245e-05, -1.825e-07),
    16: (-147.2, 1.806e-02, -3.094e-03, -8.19e-04, 1.967e-04, -1.182e-05, 9.223e-08, 2.937e-09),
    17: (9.633, -8.385e-02, 1.875e-02, -2.317e-03, 2.128e-04, -1.438e-05, 5.819e-07, -1.003e-08),
    18: (-4.676, -5.101e-02, 1.431e-02, -2.861e-03, 3.59e-04, -2.633e-05, 1.025e-06, -1.628e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493735B2/example-15")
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

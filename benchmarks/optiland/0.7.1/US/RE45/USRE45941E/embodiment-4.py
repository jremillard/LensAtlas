"""USRE45941E/embodiment-4: miniature camera lens, 5 elements, 5.187 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.187 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.119, 0.626, (1.5441, 56)),  # 1: stop
    (-11.544, 0.208, None),
    (-3.147, 0.298, (1.585, 30)),
    (9.796, 0.373, None),
    (2.701, 0.428, (1.5441, 56)),  # 5
    (3.842, 0.837, None),
    (-2.253, 0.75, (1.5247, 56.26)),
    (-1.467, 0.401, None),
    (1.656, 0.587, (1.5247, 56.26)),
    (0.981, 0.874, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.742, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.177, -7.51e-03, 1.743e-03, -1.246e-02, 5.493e-03, -8.377e-03, 4.978e-03, -3.5e-03),
    2: (0.0, 2.507e-02, -1.481e-02, -1.129e-02, -1.181e-02, 3.172e-03, 0.0, 0.0),
    3: (-5.094, 1.526e-01, -1.113e-01, 5.074e-02, -1.533e-02, -1.395e-02, 1.133e-02, 0.0),
    4: (0.0, 9.71e-02, -4.05e-02, 1.124e-02, 1.365e-02, -1.474e-02, 5.407e-03, 0.0),
    5: (-11.168, -3.599e-02, -8.738e-03, -4.179e-03, 2.048e-03, 0.0, 0.0, 0.0),
    6: (0.129, -4.051e-02, -4.801e-03, -6.52e-04, 5.65e-04, 0.0, 0.0, 0.0),
    7: (-0.654, 6.564e-02, -4.702e-02, 2.607e-02, -7.359e-03, 8.648e-04, 0.0, 0.0),
    8: (-0.694, 3.49e-02, -3.356e-03, -1.098e-03, 1.296e-03, -1.421e-04, 0.0, 0.0),
    9: (-10.501, -7.077e-02, 1.589e-02, -1.963e-03, 4.145e-05, 2.045e-05, -1.557e-06, -2.866e-09),
    10: (-4.578, -5.003e-02, 1.088e-02, -1.968e-03, 2.477e-04, -2.068e-05, 9.622e-07, -1.548e-08),
    12: (0.003172, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE45941E/embodiment-4")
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

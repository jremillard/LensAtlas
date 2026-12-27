"""US10768394B2/embodiment-11: miniature camera lens, 4 elements, 1.81 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.81 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.086, None),  # 1: stop
    (-0.594, 0.162, (1.536, 56.1)),
    (-0.679, 0.01, None),
    (1.068, 0.386, (1.535, 56)),
    (1.395, 0.252, None),  # 5
    (1.515, 0.709, (1.507, 56.4)),
    (-0.865, 0.381, None),
    (-0.335, 0.401, (1.641, 19.5)),
    (-0.543, 0.2, None),
    (INF, 0.145, (1.508, 64.2)),  # 10
    (INF, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1775, 1.8666e+00, -1.0941e+01, 6.5651e+01, -1.689e+02, 0.0, 0.0, 0.0),
    3: (0.24745, 1.9132e+00, 2.5737e+00, -1.4153e+01, 4.6668e+01, 0.0, 0.0, 0.0),
    4: (-21.885, 5.1965e-01, -3.4174e+00, 1.2647e+01, -3.1192e+01, 2.929e+01, 7.5984e-01, 0.0),
    5: (-28.059, -1.0459e+00, 1.2095e+00, -4.105e+00, 7.7627e+00, -7.8168e+00, 0.0, 0.0),
    6: (-0.65887, -4.9772e-01, -3.7584e-02, 1.1644e+00, -1.2425e+01, 2.9713e+01, -2.0779e+01, -2.0006e-01),
    7: (-0.696, 3.4437e-01, -4.603e-01, -1.4706e+00, 1.8243e+00, 2.3583e+00, -2.9939e+00, 0.0),
    8: (-1.6472, -2.643e-01, 4.2745e+00, -2.5923e+01, 6.8189e+01, -8.3066e+01, 3.8507e+01, 0.0),
    9: (-1.3038, 5.4982e-01, 8.7275e-01, -4.6129e+00, 8.2569e+00, -7.0119e+00, 2.5548e+00, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-11")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

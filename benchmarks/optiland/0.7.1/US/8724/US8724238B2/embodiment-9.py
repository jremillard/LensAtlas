"""US8724238B2/embodiment-9: miniature camera lens, 5 elements, 3.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.4 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (2.414, 0.705, (1.544, 55.9)),
    (-1.203, 0.249, None),
    (-0.861, 0.35, (1.64, 23.3)),
    (-3.033, 0.188, None),  # 5
    (-38.029, 0.284, (1.64, 23.3)),
    (-2.135, 0.344, None),
    (-1.948, 0.25, (1.535, 56.3)),
    (-2.335, 0.35, None),
    (-1.853, 0.28, (1.535, 56.3)),  # 10
    (-28.571, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.8652, -1.5064e-01, -1.488e-01, -5.7989e-01, -6.7705e-01, -4.6832e-01, 0.0, 0.0),
    3: (-1.0, -1.9159e-01, -2.1965e-01, 5.0795e-01, -7.3277e-01, 2.097e-02, 0.0, 0.0),
    4: (-2.3975, 6.9327e-03, 4.5723e-01, -1.0035e-01, -7.3462e-02, 3.4088e-02, 0.0, 0.0),
    5: (-4.0755, -1.5547e-02, 2.3051e-01, -2.031e-01, 1.031e-01, -1.0543e-01, 0.0, 0.0),
    6: (-1.0, -2.1365e-01, -2.3127e-01, -2.1856e-01, 3.0824e-01, -9.473e-02, 7.1897e-02, 1.6716e-02),
    7: (-20.0, -5.7592e-02, -2.5e-01, -1.7346e-02, 1.7893e-02, 2.6986e-01, 0.0, 0.0),
    8: (-1.3916, 1.9311e-01, -3.9007e-01, 8.3446e-02, -7.7148e-02, 1.0334e-01, 0.0, 0.0),
    9: (0.39631, 8.0093e-02, -3.2415e-02, -2.6954e-03, -7.7952e-03, 4.6374e-03, 0.0, 0.0),
    10: (-0.72195, -6.0488e-02, 7.7455e-02, -7.1064e-03, -1.3031e-02, -2.2614e-03, 0.0, 0.0),
    11: (-1.0, -2.8715e-02, -2.576e-02, 1.266e-02, -2.9308e-03, -2.1531e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-9")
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

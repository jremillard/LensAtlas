"""USRE45941E/embodiment-3: miniature camera lens, 5 elements, 5.269 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.269 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.093, 0.608, (1.5441, 56)),  # 1: stop
    (-25.611, 0.211, None),
    (-4.074, 0.307, (1.585, 30)),
    (11.977, 0.336, None),
    (3.166, 0.478, (1.5441, 56)),  # 5
    (4.064, 0.731, None),
    (-2.478, 0.79, (1.5247, 56.26)),
    (-1.54, 0.274, None),
    (3.353, 0.859, (1.5247, 56.26)),
    (1.488, 0.794, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.123, -8.004e-03, 4.932e-05, -1.335e-02, 4.345e-03, -9.202e-03, 4.586e-03, -3.708e-03),
    2: (0.0, 1.747e-02, -2.375e-02, -1.468e-02, -1.094e-02, 3.436e-03, 0.0, 0.0),
    3: (-1.357, 1.466e-01, -1.114e-01, 5.11e-02, -1.663e-02, -1.384e-02, 1.328e-02, 0.0),
    4: (0.0, 9.639e-02, -4.03e-02, 1.113e-02, 1.39e-02, -1.439e-02, 5.879e-03, 0.0),
    5: (-11.659, -4.371e-02, -5.274e-03, -3.02e-03, 2.317e-03, 0.0, 0.0, 0.0),
    6: (0.351, -4.084e-02, -3.546e-03, -2.715e-05, 7.2e-04, 0.0, 0.0, 0.0),
    7: (-0.29, 5.558e-02, -4.774e-02, 2.575e-02, -7.317e-03, 9.431e-04, 0.0, 0.0),
    8: (-0.648, 3.087e-02, -6.449e-03, -1.021e-03, 1.386e-03, -1.344e-04, 0.0, 0.0),
    9: (-12.746, -7.043e-02, 1.531e-02, -2.006e-03, 4.195e-05, 2.091e-05, -1.493e-06, 8.4e-10),
    10: (-4.901, -4.574e-02, 1.069e-02, -2.047e-03, 2.484e-04, -1.994e-05, 1.002e-06, -2.527e-08),
    12: (0.003436, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE45941E/embodiment-3")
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

"""US9341815B1/embodiment-8: miniature camera lens, 3 elements, 1.97 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.97 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.851, 0.486, (1.507, 56.8)),  # 1
    (-97.921, 0.029, None),
    (INF, 0.385, None),  # 3: stop
    (-0.767, 0.375, (1.57, 30.2)),
    (-0.484, 0.149, None),  # 5
    (5.604, 0.2, (1.615, 23.4)),
    (0.553, 0.27, None),
    (INF, 0.3, (1.57, 30.2)),
    (INF, 0.109, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.070344, -1.7581e-01, 6.0806e-01, -5.1866e+00, 9.7123e+00, 4.3444e+00, -8.1166e+01, 1.0266e+02),
    2: (-90.0, -2.2401e-01, -4.3152e-01, -3.0812e+00, 1.0331e+01, 0.0, 0.0, 0.0),
    4: (-6.6076, -1.9018e+00, -1.8886e+01, 3.1337e+02, -2.5527e+03, 1.3826e+04, -4.2587e+04, 5.3537e+04),
    5: (-3.4153, -2.5529e+00, 1.1223e+01, -5.4473e+01, 2.2084e+02, -3.1587e+02, 1.8698e+01, 1.2883e+02),
    6: (-17.713, -5.4677e+00, 3.2609e+01, -1.3676e+02, 3.9497e+02, -7.2324e+02, 7.3446e+02, -3.0926e+02),
    7: (-12.526, -1.6984e+00, 4.655e+00, -7.527e+00, 3.1265e+00, 7.887e+00, -1.191e+01, 4.9157e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341815B1/embodiment-8")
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

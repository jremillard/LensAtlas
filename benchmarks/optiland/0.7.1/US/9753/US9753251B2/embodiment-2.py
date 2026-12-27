"""US9753251B2/embodiment-2: miniature camera lens, 3 elements, 2.657 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 3000.0
STOP = 1
EPD = 2.657 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.09475, None),  # 1: stop
    (2.34707, 1.0667, (1.544, 56.09)),
    (-1.86351, 0.45007, None),
    (-0.39266, 0.23506, (1.642, 22.46)),
    (-0.68328, 0.025, None),  # 5
    (1.15823, 1.13559, (1.544, 56.09)),
    (2.9662, 0.16168, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.70002, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-2.106492, -6.754296e-02, 6.294665e-02, -2.047452e-01, -8.475698e-01, 3.189158e+00, -4.412462e+00, 2.186575e+00, 0.0),
    3: (0.4299803, -1.508778e-01, 3.752543e-01, -3.62959e+00, 1.357648e+01, -2.510172e+01, 2.500327e+01, -1.288695e+01, 2.694394e+00),
    4: (-1.598743, 1.275702e+00, -7.907872e+00, 2.819797e+01, -5.467939e+01, 6.205611e+01, -4.132986e+01, 1.50026e+01, -2.297431e+00),
    5: (-2.757916, 1.140281e-01, -9.716749e-01, 2.946014e+00, -2.13909e+00, -1.13876e+00, 2.126069e+00, -7.837237e-01, 3.570174e-02),
    6: (-0.3519144, -8.446172e-01, 1.348178e+00, -1.681777e+00, 6.60941e-01, 1.163367e+00, -1.849423e+00, 1.043454e+00, -2.187935e-01),
    7: (-2.9645, -8.658138e-02, 9.974273e-02, -1.529451e-01, 1.319258e-01, -6.499334e-02, 1.814197e-02, -2.664658e-03, 1.581428e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753251B2/embodiment-2")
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

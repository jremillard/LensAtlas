"""US12287458B2/embodiment-2: camera lens, 5 elements, 30.76 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 30.76 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.865, 3.6, (1.545, 56.1)),  # 1
    (-228.092, 0.078, None),
    (INF, 2.216, None),  # 3: stop
    (-53.311, 1.675, (1.679, 18.4)),
    (11.883, 0.469, None),  # 5
    (-132.31, 2.798, (1.614, 26)),
    (-18.172, 0.464, None),
    (7.699, 1.756, (1.66, 20.4)),
    (9.05, 1.224, None),
    (5.74, 0.779, (1.534, 56)),  # 10
    (4.788, 10.0, None),
    (INF, 0.56, (1.517, 64.2)),
    (INF, 5.957, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13308, 8.2497e-08, -2.9068e-06, 2.9662e-07, -1.7249e-08, 4.8577e-10, -6.7965e-12, 0.0),
    2: (50.0, 1.0424e-05, 5.9975e-06, 1.3628e-07, -3.485e-08, 1.2224e-09, -1.9042e-11, 0.0),
    4: (-7.4366, -2.0575e-03, 2.3862e-04, -1.6854e-05, 6.9977e-07, -1.6671e-08, 1.5441e-10, 0.0),
    5: (-8.9604, -3.7062e-03, 5.1337e-04, -4.4442e-05, 2.2e-06, -5.5963e-08, 5.4098e-10, 0.0),
    6: (50.0, -4.5267e-04, 2.2003e-04, -2.3879e-05, 1.2352e-06, -2.2187e-08, -1.8721e-10, 7.059e-12),
    7: (-69.368, 2.9644e-04, -1.0693e-05, -2.9664e-06, 5.6599e-07, -3.7415e-08, 1.2484e-09, -1.6107e-11),
    8: (-5.0299, 1.0339e-03, -1.5921e-04, 1.651e-05, -1.0773e-06, 4.199e-08, -8.0006e-10, 4.9769e-12),
    9: (-20.675, 1.6359e-03, -2.2328e-04, 2.6137e-05, -2.1449e-06, 1.0706e-07, -2.6703e-09, 2.4415e-11),
    10: (-6.983, -8.9117e-04, -1.8407e-04, 2.1176e-05, -1.689e-06, 9.4962e-08, -2.873e-09, 3.4057e-11),
    11: (-3.0456, -2.0288e-03, 1.8788e-05, -5.3182e-07, 1.6807e-07, -7.0935e-09, 5.6436e-11, 8.9925e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-2")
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

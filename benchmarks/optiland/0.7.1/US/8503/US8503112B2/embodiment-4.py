"""US8503112B2/embodiment-4: miniature camera lens, 4 elements, 4.27 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.27 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.3455, 0.664, (1.53, 55.8)),  # 1
    (18.2582, 0.153, None),
    (INF, 0.762, None),  # 3: stop
    (-32.832, 0.336, (1.633, 23.4)),
    (5.0216, 0.147, None),  # 5
    (73.1241, 2.8, (1.53, 55.8)),
    (-1.2746, 0.087, None),
    (1.86114, 0.665, (1.633, 23.4)),
    (0.89411, 1.3, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.88382e-03, 2.24706e-03, -3.67405e-03, 1.17048e-03, -5.4389e-04, 0.0, 0.0),
    2: (-1.0, -2.3785e-03, -9.57198e-03, 1.752e-03, -2.00168e-03, 3.6676e-04, 0.0, 0.0),
    4: (-1.0, -1.07945e-01, 3.5176e-02, -3.29252e-02, 8.19437e-03, -3.48922e-03, 0.0, 0.0),
    5: (-1.0, -5.66326e-02, 1.41041e-02, -4.96038e-03, 5.0761e-04, 4.24308e-05, 0.0, 0.0),
    6: (-83.0, 3.68427e-02, -4.47081e-02, 3.23636e-02, -1.51021e-02, 4.24611e-03, -6.44904e-04, 4.0568e-05),
    7: (-2.82353, -2.82007e-02, 1.37607e-03, 1.25708e-04, -1.00206e-04, 1.15157e-05, 1.85799e-07, 0.0),
    8: (-4.18499, -1.20293e-02, -7.62814e-04, 3.0765e-04, -1.87004e-05, -7.88863e-06, 1.66461e-06, -1.01256e-07),
    9: (-2.80751, -1.47932e-02, 8.95388e-04, 2.14323e-04, -9.03545e-05, 1.36069e-05, -9.7029e-07, 2.64401e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8503112B2/embodiment-4")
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

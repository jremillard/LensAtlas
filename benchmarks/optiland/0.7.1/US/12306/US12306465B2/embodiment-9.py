"""US12306465B2/embodiment-9: miniature camera lens, 5 elements, 6.31 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.31 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.673, None),  # 1: stop
    (9.7756, 2.3, (1.544, 56)),
    (-12.4297, 1.322, None),
    (-2.4169, 1.9, (1.639, 23.5)),
    (-4.063, 0.299, None),  # 5
    (3.5964, 2.9, (1.629, 58.6)),
    (1.6189, 0.1, None),
    (1.6662, 1.146, (1.66, 20.4)),
    (-4.6657, 0.15, None),
    (-3.9214, 0.5, (1.705, 14)),  # 10
    (8.5164, 1.674, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.81702, -2.69588e-03, -2.35701e-04, 1.65992e-05, -4.24276e-06, 0.0, 0.0),
    3: (-0.480529, -3.90377e-03, -3.14553e-04, 8.05532e-06, 6.16111e-08, 0.0, 0.0),
    4: (-0.634779, 1.55934e-02, -1.99938e-03, 1.76792e-04, -3.62046e-06, 0.0, 0.0),
    5: (-3.45873, 2.39519e-05, -3.54361e-04, 2.70557e-05, -5.128e-07, 0.0, 0.0),
    6: (-0.566682, -2.90261e-03, 9.19099e-05, -7.58688e-06, 6.26519e-08, 0.0, 0.0),
    7: (-50.0, -2.11821e-03, 3.92982e-05, -8.57754e-06, 3.47402e-07, 0.0, 0.0),
    8: (-50.0, -4.36537e-04, -9.64679e-05, -7.17943e-06, 2.38211e-07, 1.79732e-08, 0.0),
    9: (-9.51697, 8.34036e-03, 1.5526e-04, -3.87839e-05, -1.51202e-06, 1.63219e-07, 0.0),
    10: (-15.5001, 8.24501e-03, 1.18368e-04, 5.54486e-06, -1.46952e-06, -5.54643e-08, 5.1707e-09),
    11: (2.82434, 7.85415e-03, -8.02542e-04, 7.79316e-05, 9.65606e-06, -8.26137e-07, -1.4066e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12306465B2/embodiment-9")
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

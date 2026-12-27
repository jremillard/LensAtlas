"""US10310230B2/embodiment-9: camera lens, 5 elements, 11.3 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.3 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.33, None),  # 1: stop
    (3.857, 1.8, (1.545, 56.1)),
    (-6.959, 0.125, None),
    (-3.723, 0.431, (1.614, 26)),
    (13.941, 0.598, None),  # 5
    (3.719, 1.079, (1.614, 26)),
    (3.556, 0.076, None),
    (4.029, 1.677, (1.661, 20.3)),
    (5.926, 0.764, None),
    (11.277, 0.528, (1.566, 37.4)),  # 10
    (5.828, 0.05, None),
    (INF, 1.21, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.712, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.61874, -2.2706e-03, 3.3389e-04, -3.1003e-04, 3.6329e-05, -5.365e-06, 0.0, 0.0),
    3: (-1.7051, 5.1709e-03, 8.254e-03, -1.3536e-02, 6.6084e-03, -1.4578e-03, 1.2285e-04, 0.0),
    4: (-0.98681, 3.4599e-02, -1.1548e-02, 8.9157e-04, 5.8151e-04, 2.1689e-04, -1.7507e-04, 2.4566e-05),
    5: (-38.404, -7.5274e-03, -1.1287e-02, 1.7131e-02, -9.9371e-03, 3.8437e-03, -8.7614e-04, 8.2591e-05),
    6: (-5.6184, -3.828e-02, 3.1215e-03, 6.6552e-03, -1.7453e-03, 8.3843e-05, 9.4689e-06, 0.0),
    7: (0.74652, -8.4431e-02, 9.6087e-02, -6.4819e-02, 2.4631e-02, -4.5747e-03, 3.2142e-04, 0.0),
    8: (1.8031, -4.3242e-02, 8.4075e-02, -6.361e-02, 2.4084e-02, -4.6116e-03, 3.528e-04, 0.0),
    9: (8.2403, 2.389e-03, 2.2896e-02, -1.4462e-02, 3.9527e-03, -5.5481e-04, 5.0639e-05, 0.0),
    10: (11.034, -8.0581e-02, 3.1185e-02, -9.5859e-03, 1.1679e-03, 3.9814e-05, 0.0, 0.0),
    11: (-4.043, -7.2555e-02, 2.5699e-02, -8.7997e-03, 1.7197e-03, -1.5456e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-9")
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

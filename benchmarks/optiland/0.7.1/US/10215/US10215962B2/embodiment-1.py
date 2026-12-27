"""US10215962B2/embodiment-1: miniature camera lens, 6 elements, 0.7 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.7 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.672, 0.961, (1.545, 56.1)),  # 1
    (0.792, 2.28, None),
    (-14.865, 1.25, (1.66, 20.4)),
    (-2.718, 0.37, None),
    (-1.943, 1.5, (1.639, 23.5)),  # 5
    (-1.537, 0.403, None),
    (INF, 0.05, None),  # 7: stop
    (-9.091, 0.908, (1.544, 56)),
    (-0.869, 0.035, None),
    (-0.944, 0.5, (1.66, 20.4)),  # 10
    (-23.47, 0.087, None),
    (2.483, 1.166, (1.534, 55.9)),
    (-1.932, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.59, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.1534, -5.4359e-03, 3.2673e-04, -8.272e-06, 8.3524e-08, 0.0, 0.0, 0.0),
    2: (-1.0282, 5.2178e-02, 2.8853e-03, -1.2934e-03, 0.0, 0.0, 0.0, 0.0),
    3: (73.781, -3.6272e-02, -5.6335e-03, -7.2116e-03, 7.9863e-03, -1.5071e-03, -5.2374e-06, 0.0),
    4: (-0.69152, 4.7104e-02, -5.3896e-02, 6.968e-02, -4.3191e-02, 1.4756e-02, -7.1921e-04, 0.0),
    5: (-10.762, -3.4289e-02, 7.5213e-02, -5.7773e-02, 3.0699e-02, -9.13e-03, 0.0, 0.0),
    6: (-6.7412, -7.593e-02, 8.3208e-02, -1.0242e-01, 5.8868e-02, -1.3259e-02, 0.0, 0.0),
    8: (-46.635, 1.0227e-01, -4.8501e-01, 7.9699e-01, -2.1284e+00, 2.6588e-01, 0.0, 0.0),
    9: (-0.55896, -2.3524e-02, -3.6132e-02, 1.4598e-01, -5.5783e-01, 6.4457e-01, -5.9884e-01, 0.0),
    10: (-1.1063, -1.2098e-02, -7.2382e-02, 8.1596e-02, -2.1025e-01, 7.7681e-02, -1.2843e-02, 0.0),
    11: (90.0, 1.2659e-01, -1.8601e-01, 1.15e-01, -5.0537e-02, 1.6454e-02, -2.6557e-03, 1.8197e-04),
    12: (-4.6895, 5.151e-02, -1.6413e-01, 1.8638e-01, -1.5518e-01, 8.2535e-02, -2.3312e-02, 2.8061e-03),
    13: (-1.0591, -3.3389e-03, -1.7928e-02, 9.288e-03, -9.3607e-03, 7.7107e-03, -3.704e-03, 8.4709e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215962B2/embodiment-1")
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

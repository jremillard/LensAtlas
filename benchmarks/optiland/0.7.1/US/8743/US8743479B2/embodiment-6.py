"""US8743479B2/embodiment-6: miniature camera lens, 5 elements, 3 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.43742, 0.445, (1.53, 55.8)),  # 1
    (8.4197, 0.034, None),
    (INF, 0.154, None),  # 3: stop
    (5.2146, 0.285, (1.65, 21.4)),
    (1.88247, 0.14, None),  # 5
    (14.885, 0.453, (1.53, 55.8)),
    (-1.46977, 0.379, None),
    (-0.71428, 0.283, (1.607, 26.6)),
    (-0.79319, 0.106, None),
    (4.2452, 0.815, (1.53, 55.8)),  # 10
    (1.15645, 0.45, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.217473, -1.4097e-02, 1.49962e-01, -6.21006e-01, 1.31164e+00, -1.2497e+00, 8.55181e-02, 0.0),
    2: (-1.0, -1.51025e-01, 2.09152e-01, -4.36402e-01, 3.52083e-01, -3.72649e-01, -1.22675e-01, 0.0),
    4: (0.0122777, -5.03613e-01, 7.41048e-01, -1.54302e+00, 1.18412e+00, 1.38084e-02, 7.84953e-02, 0.0),
    5: (-14.3182, -2.39379e-01, 3.71405e-01, -4.68363e-01, 1.04413e-02, 5.23453e-02, -4.25529e-02, 0.0),
    6: (-1.0, -2.28282e-01, 2.58709e-02, 7.53003e-01, -3.67018e-01, -1.723e+00, 2.95975e+00, -1.818e+00),
    7: (1.47349, -1.23882e-02, 4.19594e-02, 9.9783e-02, 6.19564e-01, -4.48899e-01, 1.26694e-01, 0.0),
    8: (-1.87964, 2.09114e-01, -8.04085e-01, 1.21626e+00, -1.13344e+00, 2.15484e-01, 4.14914e-01, -3.81989e-01),
    9: (-0.71151, 4.58503e-01, -4.22906e-01, 1.20244e-01, 1.98288e-01, -1.26124e-01, -1.48353e-01, 1.34126e-01),
    10: (-20.0, -2.38446e-01, 9.06756e-02, -5.4773e-02, 1.40172e-02, 7.85177e-03, 5.04703e-04, -1.35532e-03),
    11: (-7.58294, -8.25898e-02, 4.05263e-02, -2.02836e-02, 5.7604e-03, -1.00518e-03, 8.92783e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-6")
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

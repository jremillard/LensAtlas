"""US8873165B1/embodiment-1: miniature camera lens, 5 elements, 3.54 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.54 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.95, 0.5, (1.544, 55.9)),  # 1: stop
    (-7.71, 0.09, None),
    (5.37, 0.25, (1.632, 23.4)),
    (1.64, 0.26, None),
    (4.42, 0.5, (1.544, 55.9)),  # 5
    (-22.05, 0.46, None),
    (-2.2, 0.56, (1.535, 55.5)),
    (-0.83, 0.03, None),
    (-40.0, 0.71, (1.535, 55.5)),
    (1.04, 0.29, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-3.14, 3.85e-02, 1.23e-02, -6.28e-02, 6.21e-02, -3.16e-02, 2.47e-03, 0.0, 0.0),
    2: (-40.0, 5.39e-02, -3.93e-02, -1.35e-02, -4.49e-03, 1.65e-03, 4.12e-03, 0.0, 0.0),
    3: (-11.9, -4.18e-02, 1.1e-01, -1.04e-01, -3.17e-02, 5.81e-02, -3.87e-03, 0.0, 0.0),
    4: (-7.3, 2.32e-02, 6.4e-02, -6e-02, -1.25e-03, 1.58e-02, -2.65e-04, 0.0, 0.0),
    5: (6.89, -8.06e-02, 1.78e-02, -3.33e-02, 5.14e-02, 1.06e-02, -1.33e-02, 0.0, 0.0),
    6: (-40.0, -3.66e-02, -1.16e-02, -2.28e-02, -1.2e-02, 2.64e-02, 1.06e-03, 0.0, 0.0),
    7: (2.09, 5.01e-02, 4.26e-02, -2.05e-02, -1.51e-03, 3.37e-03, -3.34e-03, 3.43e-03, 0.0),
    8: (-3.27, -8.99e-02, 8.46e-02, -1.17e-02, -6.23e-04, 2.53e-04, -3.44e-04, -8.79e-05, 4.89e-05),
    9: (49.3, -5.79e-02, -6.5e-03, 7.2e-03, 3.69e-04, -1.19e-03, 5.18e-05, 1.51e-04, -2.83e-05),
    10: (-7.46, -6.99e-02, 2.6e-02, -8.62e-03, 1.51e-03, -7.64e-05, -2.66e-05, 5.79e-06, -4e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8873165B1/embodiment-1")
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

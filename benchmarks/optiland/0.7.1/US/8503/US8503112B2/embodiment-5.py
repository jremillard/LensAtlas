"""US8503112B2/embodiment-5: miniature camera lens, 4 elements, 3.73 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.73 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.7365, 0.443, (1.535, 56.3)),  # 1
    (15.2059, 0.05, None),
    (INF, 0.73, None),  # 3: stop
    (-13.978, 0.3, (1.633, 23.4)),
    (7.4434, 0.159, None),  # 5
    (-7.9072, 1.983, (1.535, 56.3)),
    (-1.16023, 0.07, None),
    (1.20264, 0.446, (1.633, 23.4)),
    (0.70245, 1.3, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.291, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.446832, 3.91927e-03, -3.15557e-02, 3.05585e-02, -2.87301e-02, -5.4389e-04, 0.0, 0.0),
    2: (-43.0, -2.1691e-02, -2.01372e-02, -1.1915e-02, -5.2004e-03, 3.6676e-04, 0.0, 0.0),
    4: (43.0, -1.44944e-01, 1.14304e-02, -2.57621e-02, -7.47488e-03, -3.48922e-03, 0.0, 0.0),
    5: (-57.3519, -6.3887e-02, 1.57988e-02, -5.55882e-03, 1.12494e-03, 4.24126e-05, 0.0, 0.0),
    6: (-4.79981, 3.70129e-02, -4.09632e-02, 3.26666e-02, -1.51638e-02, 4.25083e-03, -6.44902e-04, 4.0568e-05),
    7: (-2.4284, -3.38933e-02, 1.24292e-03, -3.8796e-04, -1.94819e-04, 3.591e-05, 1.4164e-05, 0.0),
    8: (-4.38765, -6.12725e-03, -3.53067e-03, 6.21667e-04, 4.68332e-06, -1.10846e-05, 1.38917e-06, -7.38595e-08),
    9: (-2.74142, -1.84274e-02, 1.13967e-03, 1.44613e-04, -7.95838e-05, 1.45672e-05, -1.22414e-06, 3.73632e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8503112B2/embodiment-5")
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

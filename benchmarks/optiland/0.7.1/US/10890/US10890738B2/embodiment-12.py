"""US10890738B2/embodiment-12: miniature camera lens, 5 elements, 5.33 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.33 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.415, None),  # 1: stop
    (1.496, 0.673, (1.545, 56.1)),
    (-16.15, 0.035, None),
    (-7.676, 0.2, (1.632, 23.4)),
    (11.92, 0.489, None),  # 5
    (INF, 0.01, None),
    (-3.446, 0.2, (1.582, 30.2)),
    (-7.422, 1.184, None),
    (-6.674, 0.731, (1.69, 16.7)),
    (-7.372, 0.084, None),  # 10
    (6.224, 0.35, (1.534, 55.9)),
    (2.417, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.484, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0012623, -7.1551e-03, 1.8301e-02, -4.6862e-02, 4.1687e-02, -9.381e-03, -1.9049e-02, 4.9434e-03, 0.0),
    3: (0.0, -1.5326e-02, 3.5565e-01, -8.3022e-01, 8.2449e-01, -3.9985e-01, 7.4728e-02, 0.0, 0.0),
    4: (0.0, 9.6958e-02, 3.0121e-01, -7.2599e-01, 7.1978e-01, -3.1063e-01, 5.1902e-02, 0.0, 0.0),
    5: (89.927, 1.5034e-01, -2.9353e-03, 1.9945e-01, -4.534e-01, 6.1374e-01, -2.4394e-01, 0.0, 0.0),
    7: (-66.694, 3.9711e-02, 3.6226e-01, -5.6829e-01, 6.0212e-01, -2.218e-01, 0.0, 0.0, 0.0),
    8: (0.0, 2.3596e-01, -7.9012e-02, 3.3389e-01, -6.3769e-01, 7.2678e-01, -2.5574e-01, 0.0, 0.0),
    9: (27.622, 7.6308e-03, -8.8173e-02, 1.6647e-01, -3.2254e-01, 3.492e-01, -2.0151e-01, 4.8285e-02, 0.0),
    10: (16.636, -1.1155e-01, 1.7231e-01, -1.5609e-01, 5.9473e-02, -3.2891e-03, -3.4954e-03, 6.5294e-04, 0.0),
    11: (-1.0, -5.0144e-01, 5.2766e-01, -3.2095e-01, 6.8268e-02, 3.9824e-02, -3.0153e-02, 7.5158e-03, -6.8915e-04),
    12: (0.0, -3.9464e-01, 3.6664e-01, -2.8533e-01, 1.6136e-01, -6.1769e-02, 1.4966e-02, -2.0572e-03, 1.2068e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10890738B2/embodiment-12")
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

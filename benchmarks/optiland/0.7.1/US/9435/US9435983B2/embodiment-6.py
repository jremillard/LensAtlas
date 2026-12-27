"""US9435983B2/embodiment-6: miniature camera lens, 6 elements, 3.56 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.56 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.348, None),  # 1: stop
    (2.026, 0.668, (1.544, 55.9)),
    (-313.924, 0.085, None),
    (2.449, 0.22, (1.65, 21.4)),
    (1.523, 0.335, None),  # 5
    (4.804, 0.735, (1.544, 55.9)),
    (44.763, 0.2, None),
    (-2.853, 0.3, (1.65, 21.4)),
    (-2.722, 0.03, None),
    (4.8, 0.82, (1.53, 55.8)),  # 10
    (-23.385, 0.284, None),
    (1.895, 0.373, (1.535, 55.7)),
    (0.99, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.025231, -2.1697e-03, -1.5564e-02, 4.8537e-02, -7.0191e-02, 4.9244e-02, -1.4568e-02, 0.0),
    3: (-90.0, -1.2879e-01, 3.6044e-01, -4.9037e-01, 3.7513e-01, -1.6061e-01, 2.7724e-02, 0.0),
    4: (-34.012, -1.5996e-01, 4.2046e-01, -5.2503e-01, 3.6553e-01, -1.5567e-01, 3.0825e-02, 0.0),
    5: (-14.671, 1.0139e-01, -2.4722e-01, 5.1516e-01, -5.7294e-01, 3.0735e-01, -6.248e-02, -4.9113e-05),
    6: (-88.482, -1.2058e-02, -3.2009e-02, 3.3267e-02, -3.6492e-02, 3.8758e-02, -1.115e-02, 0.0),
    7: (90.0, -1.6019e-01, 1.3916e-01, -1.259e-01, -1.159e-01, 3.1538e-01, -2.0246e-01, 4.3038e-02),
    8: (0.50059, -6.0561e-02, 2.345e-01, -4.1468e-01, 3.9908e-01, -1.7443e-01, 2.7579e-02, -1.6343e-04),
    9: (-21.742, -1.3974e-01, 2.6777e-01, -3.0719e-01, 2.1794e-01, -7.9814e-02, 1.1768e-02, -1.3763e-04),
    10: (4.8351, -2.7219e-02, 2.8366e-02, -7.9098e-02, 5.4081e-02, -1.7458e-02, 2.0646e-03, 0.0),
    11: (-90.0, -7.5015e-03, 2.2581e-02, -2.6483e-02, 1.0544e-02, -1.8774e-03, 1.1865e-04, 0.0),
    12: (-6.1873, -3.5794e-01, 1.8315e-01, -5.8871e-02, 1.3707e-02, -2.2449e-03, 2.329e-04, -1.1228e-05),
    13: (-3.1781, -2.3224e-01, 1.5911e-01, -7.5174e-02, 2.2763e-02, -4.1782e-03, 4.1536e-04, -1.6933e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435983B2/embodiment-6")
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

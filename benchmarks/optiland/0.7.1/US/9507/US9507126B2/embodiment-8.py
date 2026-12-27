"""US9507126B2/embodiment-8: miniature camera lens, 6 elements, 3.86 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.132, None),  # 1: stop
    (3.247, 0.517, (1.544, 55.9)),
    (4.01, 0.147, None),
    (1.464, 0.255, (1.544, 55.9)),
    (1.543, 0.21, None),  # 5
    (5.557, 1.175, (1.544, 55.9)),
    (-2.143, 0.21, None),
    (-1.078, 0.689, (1.639, 23.5)),
    (-2.958, 0.05, None),
    (2.343, 0.931, (1.544, 55.9)),  # 10
    (6.506, 0.089, None),
    (1.046, 0.414, (1.544, 55.9)),
    (0.923, 1.0, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.32, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4674, -9.1022e-03, -1.2258e-02, 6.0037e-03, -7.217e-03, 5.1849e-04, -5.0511e-04, 0.0),
    3: (-75.978, -4.9171e-02, -2.8958e-02, 4.2349e-02, -4.827e-02, 2.1462e-02, -3.4142e-03, 0.0),
    4: (-10.679, 7.9086e-02, -3.4458e-01, 3.6304e-01, -2.4519e-01, 9.0216e-02, -1.35e-02, 0.0),
    5: (-8.4885, 1.145e-01, -3.1604e-01, 3.3422e-01, -2.1596e-01, 6.4798e-02, -7.104e-03, 0.0),
    6: (-40.891, 1.0609e-02, -3.5046e-02, 4.47e-02, -2.4152e-02, -1.0138e-02, 5.3198e-03, 0.0),
    7: (-1.4297, -5.6803e-02, 2.2621e-02, -2.9164e-02, 1.1846e-02, 2.5045e-04, -1.0165e-03, 1.658e-04),
    8: (-0.95093, 6.3511e-02, 4.9946e-03, -4.9633e-02, 3.369e-02, -7.4777e-03, 4.8543e-04, 0.0),
    9: (-10.448, -7.403e-02, 4.8369e-02, -2.8593e-02, 1.1737e-02, -2.5603e-03, 2.409e-04, 0.0),
    10: (-2.6083, 1.2954e-02, -2.0207e-02, 8.1548e-03, -3.0324e-03, 5.6558e-04, -3.6732e-05, 0.0),
    11: (-46.897, 9.7065e-02, -4.3129e-02, 8.9991e-03, -1.0508e-03, 6.9145e-05, -2.2239e-06, 0.0),
    12: (-1.0721, -1.9274e-01, 3.7674e-02, -3.0942e-03, 3.2262e-04, -9.481e-05, 1.3064e-05, -6.2291e-07),
    13: (-1.0634, -2.3406e-01, 7.5334e-02, -1.7769e-02, 2.9066e-03, -2.9245e-04, 1.5819e-05, -3.4887e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-8")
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

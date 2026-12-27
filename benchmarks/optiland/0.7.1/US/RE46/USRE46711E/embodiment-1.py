"""USRE46711E/embodiment-1: miniature camera lens, 7 elements, 4.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.01 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.232, None),  # 1: stop
    (2.43471, 0.432, (1.544, 55.9)),
    (6.1844, 0.129, None),
    (2.61713, 0.23, (1.64, 23.3)),
    (2.06755, 0.227, None),  # 5
    (8.4272, 0.408, (1.544, 55.9)),
    (50.0975, 0.148, None),
    (8.6163, 0.475, (1.544, 55.9)),
    (-10.6575, 0.369, None),
    (-1.13539, 0.26, (1.64, 23.3)),  # 10
    (-1.8719, 0.046, None),
    (5.0955, 0.96, (1.544, 55.9)),
    (-1.22451, 0.26, None),
    (-39.871, 0.519, (1.544, 55.9)),
    (1.08625, 0.8, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.82712, -1.74532e-03, 1.66444e-02, 4.28966e-03, -3.07413e-02, 3.78197e-02, -1.23654e-02),
    3: (4.62437, -5.83063e-02, 9.03971e-02, -3.60302e-02, -1.36439e-02, 1.65731e-02, -1.71803e-03),
    4: (-11.3191, -1.16345e-01, 1.17622e-01, -7.66726e-02, 7.44823e-03, 1.44225e-02, -1.00255e-02),
    5: (-6.38616, -6.30254e-02, 5.70756e-02, -2.83491e-02, 6.65499e-03, -8.04619e-03, 2.81404e-03),
    6: (0.0, -3.22408e-03, -2.88888e-03, 4.75917e-04, -2.13932e-03, 0.0, 0.0),
    7: (0.0, -2.22211e-02, 1.62467e-03, -2.71793e-03, -1.57662e-03, 0.0, 0.0),
    8: (-14.1923, -4.89368e-02, -9.79475e-03, 8.35766e-03, -3.63072e-03, -2.59001e-03, 1.02823e-03),
    9: (3.0, -2.77627e-02, -2.66788e-02, 4.86057e-03, 7.65106e-05, -1.00897e-04, 1.39343e-04),
    10: (-1.91162, 1.27682e-01, -1.56846e-01, 9.93741e-02, -4.10875e-02, 1.33686e-02, -2.16846e-03),
    11: (-2.91712, 4.41976e-02, -4.96816e-02, 2.88045e-02, -1.07348e-02, 2.93622e-03, -3.46573e-04),
    12: (1.52786, -6.23424e-02, 2.96152e-02, -8.05261e-03, 7.04579e-04, 2.48481e-05, -5.10512e-06),
    13: (-5.57551, -1.65595e-02, 1.1154e-04, 9.36251e-03, -3.77558e-03, 5.7587e-04, -3.18169e-05),
    14: (-11.2826, -5.43119e-02, 6.52054e-03, -1.28046e-04, 1.85706e-05, 1.46128e-06, -5.41596e-07),
    15: (-6.42535, -2.80684e-02, 4.82354e-03, -6.50633e-04, 5.03266e-05, -2.63079e-06, 7.71151e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46711E/embodiment-1")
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

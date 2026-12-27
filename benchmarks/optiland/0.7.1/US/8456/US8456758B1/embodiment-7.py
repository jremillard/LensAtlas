"""US8456758B1/embodiment-7: miniature camera lens, 5 elements, 3.8 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.8 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.51891, 0.534, (1.606, 43.9)),  # 1
    (84.2971, -0.025, None),
    (INF, 0.095, None),  # 3: stop
    (-6.7624, 0.259, (1.633, 23.4)),
    (7.053, 0.282, None),  # 5
    (-45.045, 0.706, (1.583, 30.2)),
    (8.5394, 0.243, None),
    (-1.5104, 0.419, (1.535, 56.3)),
    (-1.34495, 0.035, None),
    (1.22252, 0.632, (1.535, 56.3)),  # 10
    (0.99207, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.63, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.548572, -8.77589e-03, 9.29972e-03, -2.15965e-01, 1.34891e-01, -1.70676e-01, -2.10083e-02, 0.0),
    2: (14.3813, -2.19496e-01, 1.20687e-01, -1.21064e-01, 1.13708e-02, -2.6338e-02, 6.91449e-03, 0.0),
    4: (-11.1861, -1.29774e-01, 5.54426e-01, -4.89781e-01, 2.82006e-01, 2.1824e-02, 1.6502e-03, 0.0),
    5: (20.0, 1.51549e-02, 4.27206e-01, -3.90354e-01, 3.24196e-01, 1.53074e-02, -3.67519e-02, 0.0),
    6: (20.0, -2.12647e-01, -1.83439e-02, 1.26217e-01, -1.30879e-01, -2.78326e-01, 3.43775e-01, -1.61568e-01),
    7: (12.6596, -6.87614e-02, -1.16761e-01, 1.41938e-01, -5.37972e-02, -1.00481e-02, 7.62729e-03, 0.0),
    8: (-21.0744, 9.04644e-02, -4.31735e-01, 4.43891e-01, -1.51897e-01, 1.34896e-02, -6.69945e-03, 2.48163e-03),
    9: (-0.416059, 1.30928e-01, -1.4091e-01, 4.4795e-02, 6.1295e-02, -6.87483e-03, -2.02387e-02, 5.61894e-03),
    10: (-9.95724, -1.42413e-01, 5.39194e-02, -1.25394e-02, 1.53572e-03, 4.69226e-04, -1.8945e-04, 1.64383e-05),
    11: (-5.978, -7.40276e-02, 2.65036e-02, -8.06968e-03, 1.5993e-03, -1.73863e-04, 7.79377e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-7")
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

"""US8649114B2/embodiment-9: miniature camera lens, 3 elements, 3.19 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.19 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.117, None),  # 1: stop
    (1.196, 0.532, (1.544, 55.9)),
    (3.679, 0.333, None),
    (1.825, 0.3, (1.544, 55.9)),
    (1.633, 0.351, None),  # 5
    (-103.287, 1.292, (1.544, 55.9)),
    (5.15, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.69622, -3.4004e-02, 6.2968e-02, -3.7176e-01, 2.0722e-01, -5.7888e-01, -5.6824e-01),
    3: (-10.303, -1.8021e-01, -8.5659e-02, -8.3341e-01, 1.9143e-01, 5.3004e-01, -3.7201e-01),
    4: (-19.677, -7.6439e-02, -9.9716e-03, -1.2383e+00, -7.5795e-02, -2.8875e-01, -2.0166e+00),
    5: (-14.167, 6.2379e-02, 1.5491e-02, -3.0661e-01, 2.3196e-01, 2.928e-01, -1.2022e-01),
    6: (-1.0, -2.9523e-01, 2.6105e-02, 8.9417e-03, -2.7188e-02, 1.0434e-01, 7.0009e-02),
    7: (4.8843, -9.1846e-02, 3.27e-03, -2.6566e-03, 5.9963e-04, -1.0006e-04, -1.0419e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649114B2/embodiment-9")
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

"""US10007093B2/embodiment-3: miniature camera lens, 6 elements, 4.1 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.1 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.985, 0.696, (1.544, 55.9)),  # 1
    (4.475, 0.139, None),
    (INF, 0.023, None),  # 3: stop
    (4.86, 0.5, (1.66, 20.4)),
    (2.396, 0.05, None),  # 5
    (3.484, 0.901, (1.544, 55.9)),
    (-5.273, 0.23, None),
    (-3.685, 0.35, (1.544, 55.9)),
    (-1.737, 0.05, None),
    (-6.989, 0.4, (1.66, 20.4)),  # 10
    (-7.963, 0.61, None),
    (-2.038, 0.5, (1.515, 56.5)),
    (4.007, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.19, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0392, 1.1885e-02, 1.7472e-02, -1.134e-02, 7.4403e-03),
    2: (1.0, -4.6281e-02, 3.0284e-02, 1.5223e-02, -1.7886e-02),
    4: (-1.0, -1.1774e-01, 6.3394e-02, -2.2819e-02, -1.5274e-02),
    5: (-14.749, -1.7029e-03, 1.466e-02, 7.6991e-03, -1.3526e-02),
    6: (-8.8156, -4.0074e-02, 7.5755e-02, -3.1953e-02, 2.0128e-03),
    7: (-50.0, -6.4062e-02, -2.4487e-02, -1.6466e-03, -3.1038e-04),
    8: (7.3968, 4.1069e-02, -4.6216e-02, -6.1057e-02, 3.2788e-02),
    9: (-10.665, -4.66e-02, -7.0063e-02, 2.0231e-02, 5.5499e-03),
    10: (-19.374, 8.1009e-02, -2.7085e-01, 1.6322e-01, -3.7544e-02),
    11: (-1.0, 2.2999e-02, -9.3708e-02, 3.7317e-02, -5.1909e-03),
    12: (-5.7675, -1.0843e-01, -8.1441e-03, 1.9511e-03, 1.2874e-03),
    13: (-1.0, -7.0481e-02, 1.4554e-02, -1.7534e-03, 8.2109e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007093B2/embodiment-3")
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

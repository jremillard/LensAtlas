"""US10379322B2/embodiment-13: miniature camera lens, 5 elements, 8.63 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.63 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.517, 64.2)),  # 1
    (INF, 0.2, None),
    (2.514, 1.311, (1.497, 81.6)),
    (7.685, 0.244, None),
    (INF, -0.005, None),  # 5: stop
    (6.806, 0.25, (1.582, 30.2)),
    (2.462, 0.325, None),
    (9.837, 0.445, (1.582, 30.2)),
    (-9.12, 0.04, None),
    (-18.525, 0.464, (1.544, 56)),  # 10
    (-2.617, 0.04, None),
    (5.002, 0.586, (1.566, 37.4)),
    (1.532, 0.6, None),
    (INF, 5.0, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.54272, 1.7448e-03, 2.0474e-03, -2.5482e-03, 9.0922e-04, -1.9897e-04, 0.0, 0.0),
    4: (-98.612, 9.3726e-03, -2.7056e-03, -3.3363e-03, -4.2243e-04, 2.8991e-04, 0.0, 0.0),
    6: (-73.457, -1.2377e-01, 1.4078e-01, -7.8449e-02, 2.5884e-02, -4.679e-03, 3.5024e-04, 0.0),
    7: (-9.6813, -1.2453e-01, 1.2648e-01, -4.9782e-02, 7.057e-03, 3.1127e-03, -1.0729e-03, 9.822e-05),
    8: (-6.5422, -4.9434e-02, -4.3786e-03, 2.1379e-02, -1.4491e-02, 4.2505e-03, -5.2894e-04, 3.2343e-05),
    9: (-23.193, 3.5157e-02, -1.2133e-01, 1.2488e-01, -6.8992e-02, 2.0573e-02, -3.2905e-03, 2.2689e-04),
    10: (-96.418, 7.427e-02, -1.487e-01, 1.4348e-01, -6.7685e-02, 1.7197e-02, -2.3366e-03, 1.3934e-04),
    11: (-22.204, 2.2763e-02, -7.7349e-02, 1.0549e-01, -6.1029e-02, 1.9801e-02, -3.2134e-03, 2.1778e-04),
    12: (-38.593, 3.9882e-02, -1.7675e-01, 2.258e-01, -1.5469e-01, 5.9284e-02, -1.1652e-02, 9.3372e-04),
    13: (-7.6938, 5.3167e-02, -1.3189e-01, 1.5033e-01, -1.038e-01, 4.2261e-02, -9.2246e-03, 8.3163e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-13")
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

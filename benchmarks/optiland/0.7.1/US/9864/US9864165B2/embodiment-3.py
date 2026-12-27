"""US9864165B2/embodiment-3: miniature camera lens, 5 elements, 6.83 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.83 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.666, 0.907, (1.544, 55.9)),  # 1
    (-39.891, 0.1, None),
    (INF, -0.003, None),  # 3: stop
    (-53.624, 0.419, (1.639, 23.5)),
    (2.706, 0.62, None),  # 5
    (6.62, 0.385, (1.639, 23.5)),
    (39.183, 0.443, None),
    (-6.274, 0.322, (1.544, 55.9)),
    (-23.638, 0.88, None),
    (-3.072, 0.993, (1.535, 55.7)),  # 10
    (-17.008, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.622, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.9409, 1.2613e-01, -7.0846e-02, 7.6069e-02, -7.2492e-02, 4.0424e-02, -9.0161e-03),
    2: (90.0, -1.1935e-01, 2.9595e-01, -4.2127e-01, 4.2057e-01, -2.3221e-01, 4.9965e-02),
    4: (-90.0, -1.6818e-01, 5.2275e-01, -8.4007e-01, 9.492e-01, -6.0538e-01, 1.5469e-01),
    5: (5.6216, -9.2844e-02, 2.6593e-01, -3.2143e-01, 2.8766e-01, -1.289e-01, -1.6472e-02),
    6: (-9.5323, -7.2783e-02, 1.8173e-03, 1.7073e-01, -1.0773e-01, 1.8381e-02, 0.0),
    7: (-65.512, -1.1246e-01, 1.8395e-02, 8.1164e-02, 1.3559e-02, -2.064e-02, 0.0),
    8: (15.038, -9.8141e-02, -1.7138e-01, 2.5567e-01, -4.069e-02, -6.6785e-02, 2.5663e-02),
    9: (38.511, -3.1008e-02, -1.2248e-01, 2.0483e-01, -1.2192e-01, 3.2118e-02, -3.2369e-03),
    10: (1.4128, -6.2818e-02, 2.0714e-02, -1.2015e-02, 1.0757e-02, -3.5659e-03, 3.8077e-04),
    11: (57.218, -8.2969e-02, 2.6804e-02, -9.7695e-03, 2.9969e-03, -5.1384e-04, 3.5057e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-3")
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

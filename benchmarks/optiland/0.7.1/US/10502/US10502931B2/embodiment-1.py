"""US10502931B2/embodiment-1: miniature camera lens, 7 elements, 3.81 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.81 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.283, 0.18, (1.544, 55.9)),  # 1
    (16.035, 0.05, None),
    (2.235, 0.3, (1.544, 55.9)),
    (2.166, 0.219, None),
    (INF, 0.055, None),  # 5: stop
    (2.383, 0.596, (1.544, 55.9)),
    (-4.582, 0.08, None),
    (-21.121, 0.265, (1.639, 23.5)),
    (3.002, 0.31, None),
    (4.19, 0.32, (1.66, 20.3)),  # 10
    (4.022, 0.379, None),
    (-11.08, 0.824, (1.544, 55.9)),
    (-0.975, 0.05, None),
    (2.635, 0.452, (1.544, 55.9)),
    (0.73, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.674, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-38.688, -1.8249e-03, -3.803e-04, 5.9441e-04, 0.0, 0.0, 0.0),
    2: (-89.995, 4.7532e-03, 9.8005e-04, 2.479e-04, 0.0, 0.0, 0.0),
    3: (-0.8284, -4.397e-02, 8.3308e-03, -1.1061e-03, -3.4057e-03, 0.0, 0.0),
    4: (-1.8164, -9.2947e-02, 7.5693e-03, -5.6829e-04, 0.0, 0.0, 0.0),
    6: (-6.9901, 9.8867e-03, -5.7936e-02, 1.5673e-03, 4.6677e-03, 0.0, 0.0),
    7: (-90.0, 2.5072e-03, -1.9479e-01, 1.6789e-01, -5.0443e-02, 0.0, 0.0),
    8: (-2.2701, 1.4231e-01, -4.2336e-01, 4.5434e-01, -2.212e-01, 4.0731e-02, 0.0),
    9: (3.348, 2.3617e-03, -1.1317e-01, 1.0805e-01, -5.8864e-02, 1.0836e-02, 0.0),
    10: (-89.999, -2.7311e-02, -3.735e-02, 3.8364e-03, 1.4951e-02, -4.4595e-03, 0.0),
    11: (-34.298, -7.9757e-02, 3.221e-02, -2.0946e-02, -1.4362e-02, 2.1429e-02, -5.3452e-03),
    12: (14.223, 5.0135e-02, -1.0749e-01, 1.152e-01, -7.3828e-02, 2.6171e-02, -3.8358e-03),
    13: (-5.5083, -1.0616e-01, 7.5379e-02, -4.8551e-02, 2.9403e-02, -8.4596e-03, 8.5223e-04),
    14: (-0.26367, -2.4029e-01, 8.7684e-02, -1.7693e-02, 1.388e-03, 1.3904e-04, -2.3838e-05),
    15: (-4.3582, -9.5276e-02, 3.7811e-02, -1.0694e-02, 1.8312e-03, -1.7761e-04, 7.5531e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-1")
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

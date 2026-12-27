"""US8908288B2/embodiment-13: miniature camera lens, 5 elements, 3.36 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.36 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.025, None),  # 1: stop
    (2.962, 0.548, (1.544, 55.9)),
    (29.705, 0.168, None),
    (7.63, 0.532, (1.544, 55.9)),
    (-4.499, 0.186, None),  # 5
    (-1.931, 0.3, (1.633, 23.4)),
    (-16.205, 0.21, None),
    (-11.76, 1.012, (1.544, 55.9)),
    (-0.841, 0.07, None),
    (3.041, 0.506, (1.53, 55.8)),  # 10
    (0.7, 0.85, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.4544, -2.8978e-02, -1.6427e-02, -7.6389e-02, 4.6871e-02, -8.7563e-02, 0.0),
    3: (-15.0, -1.562e-01, -1.5905e-01, 1.011e-01, -1.314e-01, 3.3716e-02, 0.0),
    4: (-15.0, -1.4527e-01, -1.6398e-01, -5.0097e-02, -7.8923e-02, 6.1352e-03, 0.0),
    5: (-15.0, -5.0441e-02, -1.778e-01, 3.1809e-03, 1.8381e-02, -8.4816e-03, 0.0),
    6: (-4.1176, -1.0231e-01, -4.0379e-02, -1.1049e-02, 5.5871e-02, -1.7437e-02, 0.0),
    7: (4.0204, -6.3289e-02, 4.7638e-03, 8.0429e-03, 3.0615e-03, -2.4581e-03, 0.0),
    8: (15.0, -2.9332e-02, -3.2304e-02, -4.0498e-02, 2.4665e-02, -3.0539e-04, 1.0395e-03),
    9: (-3.6062, -9.319e-02, 4.1e-03, -1.3812e-03, -2.6976e-03, -1.8323e-04, 3.3436e-04),
    10: (-15.0, -7.6472e-02, -4.8767e-02, 3.361e-02, -3.0136e-03, -1.9449e-03, 0.0),
    11: (-3.8893, -7.8371e-02, 2.0182e-02, -3.4054e-03, 4.0522e-04, -5.0325e-05, 3.5989e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-13")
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

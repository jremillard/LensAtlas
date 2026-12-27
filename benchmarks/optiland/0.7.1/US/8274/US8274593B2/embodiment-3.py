"""US8274593B2/embodiment-3: miniature camera lens, 4 elements, 3.09 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.09 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.5006, 2.0, (1.634, 23.8)),  # 1
    (2.47425, 0.489, None),
    (-33.67, 0.482, (1.544, 55.9)),
    (-2.73214, -0.07, None),
    (INF, 1.115, None),  # 5: stop
    (5.5004, 1.469, (1.544, 55.9)),
    (-1.20316, 0.14, None),
    (6.313, 0.756, (1.633, 23.4)),
    (1.14079, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.53939, 1.37327e-02, 4.71795e-05, -7.91231e-05, 3.68356e-05, 0.0, 0.0),
    2: (1.47656, 9.1461e-02, 5.02224e-02, -4.80674e-02, 1.14708e-01, -2.26837e-06, 0.0),
    3: (-129.641, -1.63317e-02, -7.43426e-02, 1.25266e-01, -1.84266e-01, 0.0, 0.0),
    4: (-2.98316, -8.39426e-02, -3.01665e-03, -9.54436e-02, 3.99353e-02, -2.95469e-03, 0.0),
    6: (-1.0, 1.29292e-02, -1.18506e-02, 5.23052e-03, -1.5544e-03, 2.9522e-04, -9.65038e-06),
    7: (-1.30628, 9.78797e-02, -7.41212e-02, 3.56386e-02, -9.87958e-03, 1.25012e-03, 0.0),
    8: (0.0, -1.10014e-01, 3.1985e-02, -1.7282e-02, 5.65889e-03, -6.1112e-04, 3.9406e-06),
    9: (-4.74023, -6.78327e-02, 2.32048e-02, -7.56544e-03, 1.48004e-03, -1.3579e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8274593B2/embodiment-3")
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

"""US8395853B2/table-25: miniature camera lens, 5 elements, 3.04 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.04 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.089559, 1.0, (1.514, 56.8)),  # 1
    (0.997481, 3.401, None),
    (INF, 0.1, None),  # 3: stop
    (6.842058, 0.876, (1.535, 56.3)),
    (-3.370533, 0.114, None),  # 5
    (4.607, 1.207, (1.517, 64.2)),
    (-2.265, 0.2, None),
    (-2.496144, 0.4, (1.583, 30.2)),
    (2.453082, 0.2, None),
    (7.847239, 0.791, (1.514, 56.8)),  # 10
    (-3.251997, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.6, None),
    (INF, 0.4, (1.516, 64.1)),
    (INF, 1.178, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.1454, 6.87551e-03, -1.66016e-03, -1.18811e-04, 1.27525e-05, 0.0),
    2: (-1.53296, 1.1967e-01, -1.45736e-02, -6.49388e-04, 1.67084e-03, -6.25764e-04),
    4: (-7.13555, -3.15515e-03, -9.18422e-03, 6.09842e-03, -6.56493e-03, 0.0),
    5: (-7.97938, -1.91365e-02, -5.57397e-03, 3.78801e-03, -2.25409e-03, 0.0),
    8: (1.84091, -2.86244e-02, 1.62996e-02, -5.90648e-03, 3.90288e-03, 0.0),
    9: (-1.01356, -1.95903e-02, -3.20674e-03, -1.06387e-03, 3.05352e-04, 0.0),
    10: (-41.061, 4.9346e-02, -1.86004e-03, -1.92828e-03, 5.84932e-05, 0.0),
    11: (-6.76876, 1.39819e-02, 5.43101e-03, 1.0082e-02, -2.87325e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8395853B2/table-25")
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

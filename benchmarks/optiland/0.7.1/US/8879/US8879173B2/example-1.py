"""US8879173B2/example-1: miniature camera lens, 4 elements, 3.86 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.86 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.864, 0.35, (1.6142, 26)),  # 1
    (3.942, 0.05, None),
    (INF, 0.08, None),  # 3: stop
    (1.167, 0.517, (1.5247, 56.2)),
    (67.224, 1.0, None),  # 5
    (-0.586, 0.35, (1.6142, 26)),
    (-1.384, 0.05, None),
    (0.969, 0.94, (1.5247, 56.2)),
    (2.599, 0.3, None),
    (INF, 0.3, (1.5163, 64.1)),  # 10
    (INF, 1.159, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1825.0, -9.516e-02, -2.527e-02, 8.363e-02, -3.496e-02, 0.0, 0.0, 0.0),
    2: (-2.9, -3.724e-01, 4.51e-01, -3.888e-01, 2.004e-01, 0.0, 0.0, 0.0),
    4: (-6.839, 2.518e-01, -3.07e-01, 4.098e-01, -1.907e-01, 0.0, 0.0, 0.0),
    5: (-45.43, 4.704e-02, -4.397e-02, -9.463e-02, 1.185e-01, 0.0, 0.0, 0.0),
    6: (-3.217, -3.41e-01, 5.147e-02, 7.612e-02, -1.547e-01, 3.503e-02, 1.026e-01, -2.71e-01),
    7: (-0.2938, 2.002e-05, 4.525e-02, 4.123e-02, -1.059e-02, 0.0, 0.0, 0.0),
    8: (-7.58, -2.171e-02, -2.674e-03, 3.063e-03, -4.321e-04, -4.584e-05, 7.107e-06, 1.472e-07),
    9: (-7.795, -3.459e-02, 5.139e-03, -2.142e-03, 4.452e-04, -1.347e-06, -6.215e-06, -1.097e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879173B2/example-1")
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

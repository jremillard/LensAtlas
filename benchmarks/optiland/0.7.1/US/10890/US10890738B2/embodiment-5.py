"""US10890738B2/embodiment-5: miniature camera lens, 5 elements, 5.46 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.46 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (1.481, 0.921, (1.545, 56.1)),
    (-103.396, 0.054, None),
    (2.891, 0.22, (1.66, 20.4)),
    (1.75, 0.369, None),  # 5
    (-3.19, 0.24, (1.639, 23.3)),
    (-11.122, 0.612, None),
    (INF, 0.528, None),
    (-5.71, 0.513, (1.66, 20.4)),
    (-2.74, 0.281, None),  # 10
    (-1.551, 0.352, (1.544, 56)),
    (-3.49, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10556, -1.9332e-03, 1.5922e-02, -2.2626e-02, 1.6275e-02, -5.0129e-03, 0.0, 0.0),
    3: (51.926, 2.9898e-02, -1.3091e-02, -7.0256e-03, 8.7338e-03, -2.4273e-03, 0.0, 0.0),
    4: (-2.173, -6.9471e-02, 8.4899e-02, -3.2696e-02, 8.2748e-03, 2.626e-03, 0.0, 0.0),
    5: (-0.27231, -1.1121e-01, 1.2894e-01, 7.4032e-02, 2.3329e-03, 2.3885e-02, 0.0, 0.0),
    6: (-9.3478, 1.2966e-01, 7.406e-03, 2.7245e-01, -6.7397e-01, 7.8435e-01, -4.1753e-01, 0.0),
    7: (-88.004, 2.0108e-01, 2.2805e-01, -6.704e-01, 1.455e+00, -1.6347e+00, 6.6433e-01, 0.0),
    9: (-17.387, -4.5338e-02, 3.7217e-02, -1.581e-01, 1.8677e-01, -1.013e-01, 2.0585e-02, 0.0),
    10: (-0.94774, 1.3023e-02, -4.3616e-02, -4.0137e-02, 6.2773e-02, -2.6865e-02, 3.2299e-03, 2.4578e-04),
    11: (-0.96796, 8.3152e-02, -1.7653e-01, 1.4682e-01, -5.7471e-02, 1.1375e-02, -9.0386e-04, 0.0),
    12: (-0.49222, 1.2692e-02, -9.1689e-02, 1.0447e-01, -6.2409e-02, 2.0641e-02, -3.6573e-03, 2.7329e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10890738B2/embodiment-5")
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

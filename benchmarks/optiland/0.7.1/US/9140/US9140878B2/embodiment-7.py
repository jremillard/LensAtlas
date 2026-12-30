"""US9140878B2/embodiment-7: miniature camera lens, 6 elements, 4.17 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.17 / 2.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.911, 0.523, (1.542, 62.9)),  # 1
    (15.847, 0.019, None),
    (INF, 0.344, None),  # 3: stop
    (-3.149, 0.22, (1.639, 23.5)),
    (-24.288, 0.163, None),  # 5
    (3.346, 0.568, (1.544, 55.9)),
    (22.474, 0.107, None),
    (-7.055, 0.3, (1.514, 56.8)),
    (-18.586, 0.377, None),
    (12.998, 0.704, (1.544, 55.9)),  # 10
    (-2.08, 0.343, None),
    (-25.289, 0.6, (1.535, 55.7)),
    (1.385, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.216, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.6488, 1.0818e-01, -3.7185e-02, -5.9644e-02, 1.2971e-01, -1.1721e-01, 3.9062e-02, -7.1024e-03),
    2: (-50.0, -2.6761e-03, -8.0264e-02, 2.4086e-01, -4.6822e-01, 3.7458e-01, -6.7257e-02, -4.711e-02),
    4: (-15.879, 1.0105e-01, -1.8312e-01, 3.874e-01, -6.0997e-01, 4.6568e-01, -1.0021e-01, -3.1033e-02),
    5: (-9.3905, 1.4293e-01, -1.372e-01, 2.3025e-01, -2.7996e-01, 1.8059e-01, -3.3333e-02, -7.4208e-03),
    6: (5.3383, -8.9683e-02, 2.5138e-02, -2.2385e-01, 5.2443e-01, -6.8589e-01, 4.3564e-01, -1.0212e-01),
    7: (49.004, -3.3068e-02, -3.9538e-02, -1.1142e-01, 1.5886e-01, -9.9176e-02, 2.9434e-02, -0.0017119),
    8: (-0.10978, 4.8224e-02, -2.3583e-01, 4.0917e-01, -3.9422e-01, 2.2889e-01, -7.2012e-02, 9.1979e-03),
    9: (2.7252, 6.1337e-02, -3.1594e-01, 5.3375e-01, -4.1335e-01, 1.6982e-01, -3.6339e-02, 3.1717e-03),
    10: (23.826, 8.6038e-02, -1.9908e-01, 1.6825e-01, -8.8805e-02, 2.9708e-02, -5.8726e-03, 5.1123e-04),
    11: (-10.831, 6.347e-03, -7.1768e-02, 3.7874e-02, -1.1981e-02, 4.042e-03, -8.6732e-04, 6.9938e-05),
    12: (-50.0, -1.6231e-01, -1.0414e-02, 2.5919e-02, -3.4446e-03, -7.5817e-04, 2.0647e-04, -1.3013e-05),
    13: (-6.3068, -7.6111e-02, 2.463e-02, -5.2396e-03, 6.0354e-04, -2.0972e-05, -2.7343e-06, 2.2063e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9140878B2/embodiment-7")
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

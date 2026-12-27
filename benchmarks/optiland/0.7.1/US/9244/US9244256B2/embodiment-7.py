"""US9244256B2/embodiment-7: miniature camera lens, 5 elements, 4.4 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.4 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.208, None),  # 1: stop
    (2.014, 0.546, (1.544, 55.9)),
    (-189.507, 0.05, None),
    (2.953, 0.25, (1.64, 23.3)),
    (1.85, 0.48, None),  # 5
    (-6.004, 0.745, (1.544, 55.9)),
    (-2.325, 0.326, None),
    (-0.705, 0.32, (1.64, 23.3)),
    (-1.184, 0.05, None),
    (1.226, 0.788, (1.544, 55.9)),  # 10
    (1.739, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.844, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.79489, -3.4353e-03, 2.7722e-02, -9.6163e-02, 9.6005e-02, -5.2925e-02, 0.0, 0.0),
    3: (-1.0, -1.004e-01, 2.114e-01, -3.2382e-01, 2.0155e-01, -5.7119e-02, 0.0, 0.0),
    4: (-56.344, 7.4017e-02, -1.2309e-01, 2.7177e-01, -4.1871e-01, 3.2029e-01, -9.1976e-02, 0.0),
    5: (-5.1325, -6.3195e-03, 1.1751e-01, -1.3375e-01, 7.3454e-02, -1.2297e-02, 6.8297e-03, 0.0),
    6: (-19.178, -7.1752e-02, -7.109e-02, 2.0135e-01, -2.7255e-01, 1.4443e-01, 0.0, 0.0),
    7: (-39.284, -3.7446e-01, 5.6558e-01, -8.6341e-01, 8.7286e-01, -4.4606e-01, 8.9185e-02, 0.0),
    8: (-6.1323, -6.2888e-01, 1.3082e+00, -2.1868e+00, 2.554e+00, -1.704e+00, 5.8703e-01, -8.21e-02),
    9: (-8.1505, -4.6076e-01, 6.5344e-01, -6.7532e-01, 5.0448e-01, -2.1969e-01, 4.9196e-02, -4.4239e-03),
    10: (-10.142, -1.2765e-01, 5.3443e-02, -3.1538e-02, 1.4469e-02, -3.4738e-03, 4.0861e-04, -1.8883e-05),
    11: (-4.4956, -1.0549e-01, 4.1924e-02, -1.5272e-02, 3.8696e-03, -6.1625e-04, 5.4054e-05, -1.9277e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-7")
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

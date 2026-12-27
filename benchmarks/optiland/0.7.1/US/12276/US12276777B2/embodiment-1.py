"""US12276777B2/embodiment-1: miniature camera lens, 7 elements, 2.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.01 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.906, 0.661, (1.773, 49.6)),  # 1
    (2.369, 1.704, None),
    (5.601, 0.565, (1.544, 56)),
    (1.438, 0.609, None),
    (4.829, 1.272, (1.904, 31.3)),  # 5
    (-8.968, 0.476, None),
    (INF, 0.086, None),  # 7: stop
    (4.993, 1.105, (1.544, 56)),
    (-2.662, 0.202, None),
    (-14.31, 0.522, (1.671, 19.2)),  # 10
    (2.279, 0.213, None),
    (3.925, 1.48, (1.544, 56)),
    (-11.191, 0.938, None),
    (2.035, 1.214, (1.544, 56)),
    (4.189, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.705, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-45.298, -3.1252e-02, 6.5872e-03, -9.6706e-05, -3.1451e-04, 4.7383e-05, 4.6637e-06, -1.0326e-06),
    4: (-1.9398, -1.3989e-02, 2.0591e-02, -6.3863e-03, 2.2166e-03, -3.2507e-04, -1.8711e-04, 1.0316e-04),
    8: (-2.9096, 2.4777e-02, -1.215e-02, 1.7367e-02, -1.0222e-03, -1.6274e-02, 1.2937e-02, -3.2979e-03),
    9: (-1.7416, -2.9065e-02, 1.9746e-03, 3.2175e-02, -2.9232e-02, 5.2811e-03, 2.5273e-03, -1.0158e-03),
    10: (108.0, -1.4354e-01, 5.446e-02, 6.1999e-03, -2.2899e-02, 1.0791e-02, -4.4244e-03, 1.0182e-03),
    11: (-4.9702, -6.7933e-02, 3.3225e-02, -6.4885e-03, -7.0213e-04, 3.0974e-04, 3.7984e-05, -1.3839e-05),
    12: (-2.2781, -6.277e-03, -1.1228e-02, 6.7912e-03, -1.7048e-03, 6.2952e-05, 4.6708e-05, -5.9348e-06),
    13: (6.9201, -5.0674e-02, 2.0684e-02, -7.0544e-03, 1.2501e-03, -2.2342e-05, -2.9346e-05, 3.5486e-06),
    14: (-3.7921, -1.4246e-03, -6.1911e-04, 1.223e-04, -3.1188e-05, 9.0812e-07, 4.3017e-07, -3.0658e-08),
    15: (-0.089763, -1.8559e-02, 1.8364e-03, -1.5884e-04, -5.5151e-06, 1.3798e-06, -1.5306e-08, -3.4954e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12276777B2/embodiment-1")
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

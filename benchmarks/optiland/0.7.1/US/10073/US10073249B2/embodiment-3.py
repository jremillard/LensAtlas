"""US10073249B2/embodiment-3: miniature camera lens, 6 elements, 3.53 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.053, None),  # 1: stop
    (3.129, 0.238, (1.64, 23.3)),
    (2.264, 0.125, None),
    (1.805, 0.705, (1.544, 55.9)),
    (6.787, 0.146, None),  # 5
    (2.081, 0.29, (1.64, 23.3)),
    (2.179, 0.451, None),
    (-27.987, 0.568, (1.544, 55.9)),
    (-3.066, 0.259, None),
    (-1.492, 0.316, (1.64, 23.3)),  # 10
    (-1.159, 0.04, None),
    (2.782, 0.748, (1.64, 23.3)),
    (1.072, 0.65, None),
    (INF, 0.195, (1.517, 64.2)),
    (INF, 0.345, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-15.48, -5.03e-02, -1.0664e-02, 1.0128e-02, -7.5543e-03, 6.1979e-03, 0.0, 0.0),
    3: (-9.4969, -1.0061e-01, 3.5244e-03, 9.7609e-03, 6.284e-03, -1.977e-03, 0.0, 0.0),
    4: (-2.899, -1.7168e-02, 1.9073e-02, -1.7038e-02, 1.4427e-02, -5.3951e-03, -3.28e-04, 0.0),
    5: (9.01, -1.1655e-01, 6.6317e-02, -7.7285e-02, 2.2709e-02, 3.1787e-03, -1.9156e-03, 0.0),
    6: (-1.7427, -1.9213e-01, -7.464e-03, -5.0345e-02, 3.8501e-02, -4.8364e-03, 9.2297e-04, 0.0),
    7: (-2.645, -7.0445e-02, -6.8169e-02, 2.0998e-02, 3.491e-02, -2.8607e-02, 6.6281e-03, 0.0),
    8: (20.0, -4.7656e-03, -2.4795e-02, 2.5734e-02, -2.3743e-02, 1.478e-03, 6.568e-03, -1.7132e-03),
    9: (3.1416, -1.7986e-02, -1.4637e-02, 1.8902e-02, -1.6441e-02, 3.3798e-03, 1.9112e-03, 0.0),
    10: (-6.6777, -1.0652e-02, 6.9173e-03, 3.4924e-02, -4.9071e-02, 2.556e-02, -5.3466e-03, 1.389e-04),
    11: (-3.5182, -3.7861e-02, 8.4338e-02, -4.7919e-02, 2.0812e-02, -5.6914e-03, 5.9821e-04, -2.5852e-06),
    12: (-0.3837, -2.5169e-01, 1.3042e-01, -7.0343e-02, 2.745e-02, -5.7757e-03, 6.367e-04, -3.7742e-05),
    13: (-4.7563, -9.1828e-02, 4.6708e-02, -1.8997e-02, 5.1207e-03, -8.6149e-04, 8.0608e-05, -3.1647e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-3")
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

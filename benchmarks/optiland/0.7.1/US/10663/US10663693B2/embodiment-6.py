"""US10663693B2/embodiment-6: miniature camera lens, 7 elements, 4.34 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.34 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.5, None),  # 1: stop
    (1.906, 0.743, (1.545, 56.1)),
    (7.879, 0.03, None),
    (3.956, 0.225, (1.671, 19.3)),
    (2.501, 0.299, None),  # 5
    (INF, 0.06, None),
    (3.971, 0.26, (1.671, 19.3)),
    (2.984, 0.096, None),
    (5.147, 0.513, (1.544, 56)),
    (319.625, 0.409, None),  # 10
    (-11.576, 0.324, (1.566, 37.4)),
    (11.601, 0.083, None),
    (1.506, 0.371, (1.544, 56)),
    (4.047, 0.45, None),
    (2.545, 0.355, (1.534, 55.9)),  # 15
    (1.192, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0074, 1.2264e-02, 1.5228e-02, -1.9016e-02, 1.1305e-02, -2.7518e-03, -2.4138e-04, 0.0, 0.0, 0.0),
    3: (16.648, -7.6574e-02, 9.1787e-02, -7.388e-02, 3.0954e-02, -5.8091e-03, -1.2225e-04, 0.0, 0.0, 0.0),
    4: (0.43918, -9.6011e-02, 1.1381e-01, -7.2938e-02, 2.387e-02, 2.4208e-03, -2.1708e-03, 0.0, 0.0, 0.0),
    5: (-0.16234, -3.9576e-02, 3.9794e-02, -1.6197e-02, 2.7265e-03, 2.0273e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-51.092, 4.5157e-03, -5.874e-02, 3.1183e-02, -3.0207e-02, -4.0964e-03, 9.6531e-03, 0.0, 0.0, 0.0),
    8: (-27.425, 9.9727e-04, -1.2664e-01, 2.4766e-01, -2.8866e-01, 1.5449e-01, -2.8876e-02, 0.0, 0.0, 0.0),
    9: (-71.871, -1.2779e-02, -1.5475e-01, 3.0661e-01, -2.9664e-01, 1.4581e-01, -2.7704e-02, 0.0, 0.0, 0.0),
    10: (90.0, -3.1516e-02, -4.0885e-02, 4.8273e-03, 1.9829e-02, -1.2064e-02, 2.2807e-03, 0.0, 0.0, 0.0),
    11: (41.523, 4.9229e-02, -4.8636e-02, 4.0903e-02, -6.9092e-02, 4.65e-02, -1.4473e-02, 1.789e-03, 0.0, 0.0),
    12: (18.569, -2.6663e-01, 2.912e-01, -1.9222e-01, 5.2638e-02, 5.0772e-04, -2.6077e-03, 3.1998e-04, 0.0, 0.0),
    13: (-3.6733, -1.0296e-01, 1.0688e-01, -2.0926e-01, 2.4552e-01, -1.9241e-01, 9.4418e-02, -2.7125e-02, 4.1361e-03, -2.5729e-04),
    14: (-90.0, 2.5158e-01, -4.1247e-01, 3.6797e-01, -2.3131e-01, 9.7229e-02, -2.6016e-02, 4.2253e-03, -3.7914e-04, 1.4415e-05),
    15: (-28.74, -3.2085e-01, 1.9242e-01, -7.9021e-02, 2.5872e-02, -6.261e-03, 1.0292e-03, -1.0708e-04, 6.3361e-06, -1.6233e-07),
    16: (-6.4028, -2.0612e-01, 1.4386e-01, -7.5848e-02, 2.8481e-02, -7.187e-03, 1.1674e-03, -1.1638e-04, 6.4742e-06, -1.5391e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10663693B2/embodiment-6")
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

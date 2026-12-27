"""US9709776B2/embodiment-2: camera lens, 6 elements, 11.18 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.18 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7, None),  # 1: stop
    (2.772, 1.657, (1.544, 55.9)),
    (-23.142, 0.33, None),
    (-19.621, 0.411, (1.639, 23.5)),
    (4.989, 0.846, None),  # 5
    (13.439, 0.571, (1.639, 23.5)),
    (16.143, 0.581, None),
    (12.429, 0.796, (1.544, 55.9)),
    (8.459, 1.133, None),
    (-34.265, 0.847, (1.544, 55.9)),  # 10
    (5.627, 0.252, None),
    (16.343, 1.806, (1.639, 23.5)),
    (-86.775, 0.493, None),
    (INF, 0.345, (1.517, 64.2)),
    (INF, 0.502, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11097, 4.3036e-04, -2.5886e-04, 4.3189e-04, -1.3036e-04, 1.9938e-05, 0.0, 0.0),
    3: (-90.0, -5.9464e-03, -7.4234e-04, 6.3862e-03, -3.7798e-03, 9.9761e-04, -1.0236e-04, 0.0),
    4: (-78.353, -2.3947e-02, 1.6162e-02, 3.7462e-03, -6.2693e-03, 2.1063e-03, -2.5012e-04, 0.0),
    5: (-1.6827, -1.0088e-02, 2.1448e-02, -2.3871e-03, -1.4936e-03, 3.1563e-04, 0.0, 0.0),
    6: (26.884, -1.9569e-03, 5.3194e-03, 3.8794e-03, -2.6605e-03, 6.4124e-04, -6.4388e-05, 0.0),
    7: (62.618, -1.0129e-03, 4.998e-03, 2.1411e-03, -1.3415e-03, 3.5851e-04, -4.8252e-05, 0.0),
    8: (22.077, 5.0144e-04, 4.6541e-04, 5.5222e-06, 0.0, 0.0, 0.0, 0.0),
    9: (11.334, 7.4208e-04, 8.8773e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (6.192, -2.9928e-02, -3.1683e-03, 2.5016e-03, -4.0331e-04, 1.3479e-05, 2.7139e-06, -1.2225e-07),
    11: (0.95456, -4.0209e-02, 3.2127e-03, 9.6653e-04, -3.1184e-04, 3.7544e-05, -2.1447e-06, 4.7091e-08),
    12: (-50.754, -1.9647e-02, 7.69e-03, -1.4406e-03, 1.5382e-04, -9.9307e-06, 3.4577e-07, -5.3157e-09),
    13: (90.0, -2.0453e-02, 6.4154e-03, -1.013e-03, 9.0971e-05, -4.9274e-06, 1.4562e-07, -1.7985e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-2")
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

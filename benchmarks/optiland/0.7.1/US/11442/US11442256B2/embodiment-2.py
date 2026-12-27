"""US11442256B2/embodiment-2: miniature camera lens, 5 elements, 7.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.57 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.455, None),  # 1: stop
    (1.866, 0.943, (1.544, 56)),
    (-100.288, 0.035, None),
    (14.16, 0.24, (1.639, 23.5)),
    (3.788, 0.361, None),  # 5
    (INF, 1.35, None),
    (-5.754, 0.279, (1.582, 30.2)),
    (11.129, 1.224, None),
    (-8.332, 0.58, (1.669, 19.5)),
    (-2.604, 0.071, None),  # 10
    (-1.807, 0.3, (1.544, 56)),
    (-6.647, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30468, 2.8138e-03, 8.5384e-03, -1.9878e-02, 2.2751e-02, -1.2113e-02, 2.24e-03, 0.0, 0.0, 0.0),
    3: (-90.0, -1.4507e-01, 3.175e-01, -2.9237e-01, 1.2716e-01, -2.5111e-02, 2.923e-03, -4.5241e-04, 0.0, 0.0),
    4: (-3.0102, -1.6009e-01, 3.5795e-01, -2.9118e-01, 7.9676e-02, 1.6785e-02, -8.132e-03, 0.0, 0.0, 0.0),
    5: (-33.841, 5.326e-02, 1.7354e-02, 5.2703e-02, -1.1972e-01, 8.9563e-02, -1.999e-02, 0.0, 0.0, 0.0),
    7: (-0.25839, 7.9679e-04, 1.5608e-02, -1.5698e-02, 1.8068e-02, -5.8886e-02, 3.2249e-02, 0.0, 0.0, 0.0),
    8: (-11.955, 4.356e-02, 2.4749e-02, 2.104e-02, -3.1867e-02, -1.0083e-02, 1.1897e-02, 0.0, 0.0, 0.0),
    9: (2.1872, -1.0235e-02, -1.1549e-01, 1.6718e-01, -1.8632e-01, 1.6585e-01, -8.9687e-02, 2.7089e-02, -4.2216e-03, 2.5668e-04),
    10: (0.070211, 2.7622e-01, -1.1116e+00, 1.9032e+00, -1.8086e+00, 9.9371e-01, -3.0953e-01, 5.0011e-02, -3.0787e-03, -3.4658e-05),
    11: (-1.2536, 3.0393e-01, -1.2822e+00, 2.6916e+00, -2.9838e+00, 1.9252e+00, -7.5318e-01, 1.7592e-01, -2.2448e-02, 1.1939e-03),
    12: (-5.6637, -1.1925e-01, 1.6374e-01, 1.5688e-02, -1.4702e-01, 1.1579e-01, -4.5535e-02, 1.018e-02, -1.2467e-03, 6.6042e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11442256B2/embodiment-2")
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

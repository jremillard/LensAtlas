"""US9201216B2/embodiment-1: miniature camera lens, 6 elements, 3.73 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.73 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.887, 0.343, (1.53, 55.8)),  # 1
    (1.318, 0.216, None),
    (INF, -0.177, None),  # 3: stop
    (1.088, 0.443, (1.544, 55.9)),
    (4.854, 0.05, None),  # 5
    (5.099, 0.24, (1.64, 23.3)),
    (2.434, 0.272, None),
    (11.525, 0.354, (1.544, 55.9)),
    (-5.404, 0.541, None),
    (-1.741, 0.325, (1.64, 23.3)),  # 10
    (-3.063, 0.173, None),
    (1.608, 1.0, (1.544, 55.9)),
    (1.453, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.223, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.42721, -5.4031e-02, 5.9177e-02, -1.0589e-01, 1.4137e-01, -9.3821e-02, 3.432e-02, 0.0),
    2: (-7.139, -1.7315e-01, 2.8878e-02, 1.2407e-01, -2.4389e-02, -5.1438e-02, 3.6685e-02, 0.0),
    4: (-4.3409, -1.3845e-02, -5.9499e-03, -7.6694e-02, 2.0129e-02, 9.5847e-02, -1.6624e-01, 0.0),
    5: (4.6581, -2.9771e-02, 1.2998e-01, -7.9203e-01, 1.5469e-01, 1.1399e+00, -7.9308e-01, 0.0),
    6: (-18.839, -2.1825e-01, 3.5191e-01, -3.3747e-01, -4.4605e-01, 1.4191e+00, -7.8293e-01, 0.0),
    7: (-11.488, -9.9796e-02, 2.9299e-01, -5.1716e-01, 1.1826e+00, -1.3868e+00, 6.3741e-01, 0.0),
    8: (-4.2103, -3.2154e-02, -1.7932e-01, 4.0532e-01, -5.4477e-01, 8.555e-03, 6.6292e-01, -4.2904e-01),
    9: (-0.98252, 2.3481e-02, -2.2218e-01, 4.6796e-01, -6.9547e-01, 4.9832e-01, -1.1544e-01, 0.0),
    10: (-0.23812, 1.1447e-01, -4.2201e-01, 1.168e+00, -2.6388e+00, 3.39e+00, -2.3165e+00, 6.3539e-01),
    11: (3.0534, -3.0654e-01, 7.6871e-01, -1.2423e+00, 1.2329e+00, -7.3118e-01, 2.3069e-01, -2.8966e-02),
    12: (-20.0, -1.1913e-01, 5.7962e-02, -1.4355e-02, 8.3195e-04, 3.3814e-04, -6.3671e-05, 3.1667e-06),
    13: (-5.8181, -5.3305e-02, 1.8193e-02, -4.6816e-03, 7.9393e-04, -8.9826e-05, 4.484e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201216B2/embodiment-1")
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

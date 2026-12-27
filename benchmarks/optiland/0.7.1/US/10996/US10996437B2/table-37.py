"""US10996437B2/table-37: miniature camera lens, 5 elements, 3.41 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1909, None),  # 1: stop
    (1.9271, 0.5805, (1.546, 56.11)),
    (-8.4697, 0.0526, None),
    (8.6447, 0.3, (1.666, 20.37)),
    (2.2445, 0.2397, None),  # 5
    (10.9157, 0.4776, (1.546, 56.11)),
    (-13.8626, 0.4285, None),
    (-7.2832, 0.7279, (1.536, 55.77)),
    (-0.815, 0.0791, None),
    (-18.5382, 0.4381, (1.546, 56.11)),  # 10
    (0.8021, 0.8991, None),
    (INF, 0.2069, (1.517, 64.17)),
    (INF, 0.07, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.7545, 6.0069e-03, 1.6784e-01, -1.2415e+00, 4.7729e+00, -1.1625e+01, 1.7754e+01, -1.6555e+01, 8.6032e+00, -1.9111e+00),
    3: (-98.3028, -8.07e-02, 2.6162e-01, -2.491e-01, -1.8014e+00, 7.5359e+00, -1.4309e+01, 1.5077e+01, -8.4736e+00, 1.9748e+00),
    4: (61.5837, -1.0784e-01, 5.462e-01, -1.0807e+00, 2.1444e-01, 4.6725e+00, -1.314e+01, 1.77e+01, -1.2367e+01, 3.5618e+00),
    5: (0.7448, -1.075e-01, 2.9853e-01, -4.622e-01, 9.961e-01, -3.9322e+00, 1.1357e+01, -1.8479e+01, 1.5732e+01, -5.4139e+00),
    6: (86.1136, -2.2934e-01, 1.1405e+00, -9.203e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (60.6968, -8.9659e-02, -2.0145e-01, 1.1124e+00, -4.3707e+00, 1.0305e+01, -1.5111e+01, 1.3481e+01, -6.7263e+00, 1.4535e+00),
    8: (25.3624, 8.3968e-03, 3.0137e-02, -1.6752e-01, 6.8817e-02, 2.3315e-01, -3.9035e-01, 2.6107e-01, -8.2819e-02, 1.0439e-02),
    9: (-4.6194, -6.7394e-02, 5.4299e-02, -7.841e-02, 4.9968e-02, 2.1714e-02, -3.6314e-02, 1.5859e-02, -3.0879e-03, 2.3255e-04),
    10: (-44.7564, -8.2444e-02, -1.5142e-01, 1.9649e-01, -1.0273e-01, 3.1704e-02, -6.3052e-03, 8.0183e-04, -5.942e-05, 1.9408e-06),
    11: (-6.0428, -1.0531e-01, 4.1536e-02, -8.8601e-03, -9.076e-04, 1.1907e-03, -3.6582e-04, 5.8046e-05, -4.7651e-06, 1.5895e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10996437B2/table-37")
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

"""US9429737B2/embodiment-4: miniature camera lens, 6 elements, 3.69 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.69 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.996, 0.579, (1.544, 55.9)),  # 1
    (2.971, 0.111, None),
    (INF, -0.037, None),  # 3: stop
    (1.352, 0.249, (1.64, 23.3)),
    (1.279, 0.261, None),  # 5
    (9.769, 0.656, (1.544, 55.9)),
    (-2.852, 0.207, None),
    (-1.182, 0.306, (1.64, 23.3)),
    (-2.409, 0.05, None),
    (1.56, 0.27, (1.544, 55.9)),  # 10
    (3.915, 0.512, None),
    (1.817, 0.512, (1.544, 55.9)),
    (1.265, 0.492, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.536, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.962, 2.7827e-02, 1.0935e-02, 5.1713e-02, -6.4009e-02, 3.661e-02, 0.0, 0.0),
    2: (2.9999, -4.9274e-01, 1.3943e+00, -2.2434e+00, 2.0051e+00, -7.4979e-01, 0.0, 0.0),
    4: (-1.2543, -6.5988e-01, 1.3369e+00, -2.0135e+00, 1.7146e+00, -6.8999e-01, 0.0, 0.0),
    5: (-2.6495, -2.1027e-01, 2.5087e-01, -8.049e-03, -4.8545e-01, 5.2367e-01, -2.0727e-01, 0.0),
    6: (1.4592, -5.2362e-02, 5.7876e-02, -2.2714e-01, 4.3802e-01, -5.2928e-01, 1.8048e-01, 0.0),
    7: (-0.46322, -1.209e-01, -7.0862e-02, 1.4569e-01, -1.2946e-01, 1.7731e-02, 9.318e-03, 0.0),
    8: (-4.2575, -2.1893e-01, -2.0145e-02, 5.7779e-01, -7.6911e-01, 4.8783e-01, -1.2392e-01, 0.0),
    9: (0.42341, -2.8205e-01, 3.7633e-01, -2.2549e-01, 1.0427e-01, -2.5272e-02, 2.0197e-03, 0.0),
    10: (-9.999, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (2.9639, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-10.0, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-4.0484, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-4")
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

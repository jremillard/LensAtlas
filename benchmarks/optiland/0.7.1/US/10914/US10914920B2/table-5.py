"""US10914920B2/table-5: miniature camera lens, 7 elements, 4.159 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.159 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.232, None),  # 1: stop
    (2.051, 0.648, (1.5462, 55.95)),
    (12.467, 0.039, None),
    (3.646, 0.273, (1.658, 21.49)),
    (2.481, 0.55, None),  # 5
    (-5.954, 0.341, (1.727, 21.5)),
    (-7.6, 0.046, None),
    (16.399, 0.524, (1.5462, 55.95)),
    (16.3, 0.288, None),
    (-67.973, 0.535, (1.5462, 55.95)),  # 10
    (-1.331, 0.072, None),
    (-10.21, 0.418, (1.6417, 23.97)),
    (49.431, 0.288, None),
    (-8.01382268, 0.425, (1.5462, 55.95)),
    (2.013930329, 0.5, None),  # 15
    (INF, 0.21, (1.5187, 64.17)),
    (INF, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.24616, 8.7134e-03, -3.4228e-04, 4.0745e-04, 1.0503e-03, 4.4668e-05, -6.7134e-04, 1.2377e-04),
    3: (-99.009, -2.1242e-02, 7.6518e-03, 3.5581e-03, -7.7349e-04, -2.4153e-03, -7.5647e-04, 7.534e-04),
    4: (-13.799, -2.6252e-02, -4.7358e-03, 8.9054e-03, -1.9476e-03, 1.56e-04, -2.4088e-04, -3.3015e-04),
    5: (-4.3775, -3.1328e-03, -1.5017e-02, 1.6588e-03, -4.1349e-04, -1.1769e-03, -2.3299e-03, 2.5364e-03),
    6: (14.506, -3.7436e-02, -3.7589e-02, -3.1936e-02, 7.8982e-03, 1.1386e-02, -5.2191e-03, 7.1518e-03),
    7: (24.457, -1.8072e-02, -3.9807e-02, 5.5249e-03, 7.2072e-03, 1.1717e-04, -1.2119e-03, 1.5339e-03),
    8: (91.144, -4.7604e-02, 1.6164e-02, 2.2585e-03, -6.6153e-04, -5.2126e-04, -1.8412e-04, 2.6209e-05),
    9: (-18.622, -7.3328e-02, 3.1761e-03, 2.1309e-03, -4.1243e-04, -2.3675e-04, 7.3486e-06, -2.7317e-05),
    10: (99.002, -4.344e-02, -1.9856e-03, -5.5801e-04, -1.17e-03, 1.4901e-04, 9.2817e-05, 1.3514e-06),
    11: (-3.3657, -3.2812e-02, 1.8657e-02, -7.8995e-04, -3.8682e-04, -2.1754e-05, 9.2905e-06, -2.2958e-06),
    12: (-44.274, -1.2014e-02, 1.3965e-04, 3.5312e-04, -3.0603e-06, -3.5309e-05, 3.387e-08, 1.0788e-06),
    13: (74.279, -8.8375e-03, 1.4984e-04, 7.9187e-05, 8.3979e-06, -6.7669e-07, -1.1314e-07, 1.8657e-08),
    14: (2.0426, -4.2208e-03, 2.2636e-03, 3.5179e-05, -1.4531e-05, -1.1847e-06, -1.6576e-08, 1.2327e-08),
    15: (-8.97, -2.4422e-02, 4.3317e-03, -5.1049e-04, 2.0447e-05, 1.1349e-06, 1.7312e-08, -1.1326e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914920B2/table-5")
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

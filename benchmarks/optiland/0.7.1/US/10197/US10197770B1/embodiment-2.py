"""US10197770B1/embodiment-2: miniature camera lens, 7 elements, 3.865 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.865 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (49.246, 0.2, (1.8548, 24.8)),
    (19.244, 0.102, None),
    (3.266, 0.512, (1.5445, 55.99)),
    (-10.497, 0.03, None),  # 5
    (4.46, 0.265, (1.6713, 19.24)),
    (3.56, 0.374, None),
    (19.698, 0.37, (1.6713, 19.24)),
    (5.452, 0.321, None),
    (-15.268, 1.049, (1.7292, 54.67)),  # 10
    (-1.569, 0.02, None),
    (14.29, 0.568, (1.5388, 56.07)),
    (3.537, 0.25, None),
    (6.075, 0.528, (1.5388, 56.07)),
    (1.549, 0.8, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.371, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2683.0, -8.8014e-03, -1.5046e-02, 1.2605e-02, 1.704e-02, -2.6269e-03, -1.8109e-02, 0.0),
    3: (310.49, -8.718e-04, 9.4053e-03, 1.2266e-02, 2.331e-02, 2.1967e-02, -4.6134e-02, 0.0),
    4: (-2.0012, 4.6948e-04, 3.9149e-03, 6.9356e-03, 6.5655e-03, 2.9833e-03, -6.0098e-03, 0.0),
    5: (83.457, -6.8404e-02, 2.1472e-03, -7.6243e-03, 2.5918e-03, -7.3533e-04, -7.1589e-03, 9.3682e-03),
    6: (0.0, -6.906e-03, 1.5272e-04, 1.6406e-03, -9.7586e-03, -3.0951e-03, -6.6788e-05, -3.8554e-04),
    7: (0.0, -8.944e-05, 9.7535e-03, 1.3443e-03, -1.7166e-03, -4.5642e-03, -8.405e-04, 4.5336e-04),
    8: (-316.02, -1.1091e-01, -1.2217e-02, -8.2776e-03, 9.4977e-03, 6.2765e-03, -4.2141e-05, -2.6364e-03),
    9: (7.5654, -7.7932e-02, -7.1741e-03, -1.6897e-03, -1.1457e-03, 5.1056e-04, 0.0, 0.0),
    10: (57.368, -8.3165e-03, 1.5443e-02, -8.2086e-03, 1.2586e-04, 3.7289e-04, 0.0, 0.0),
    11: (-3.6403, -5.8556e-02, 2.1754e-02, -2.2257e-03, 4.0927e-04, 0.0, 0.0, 0.0),
    12: (-290.02, -2.1872e-02, 1.9998e-03, 4.898e-05, -7.059e-05, 0.0, 0.0, 0.0),
    13: (-1.8173, -2.9606e-03, -1.2818e-04, -9.6295e-06, -1.8047e-06, 0.0, 0.0, 0.0),
    14: (-0.4246, -1.5012e-04, -2.3238e-04, -8.5866e-06, 3.0051e-06, 0.0, 0.0, 0.0),
    15: (-4.0699, -1.2148e-02, 1.891e-03, -2.1375e-04, 7.8487e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197770B1/embodiment-2")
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

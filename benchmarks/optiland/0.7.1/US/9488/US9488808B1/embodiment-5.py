"""US9488808B1/embodiment-5: miniature camera lens, 6 elements, 6.4 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.4 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.399, None),  # 1: stop
    (1.663, 0.858, (1.544, 55.9)),
    (-20.891, 0.038, None),
    (-286.093, 0.33, (1.634, 23.8)),
    (3.146, 0.258, None),  # 5
    (11.876, 0.684, (1.64, 23.3)),
    (29.035, 0.175, None),
    (-8.061, 0.363, (1.535, 55.7)),
    (25.75, 0.34, None),
    (-20.08, 0.888, (1.535, 55.7)),  # 10
    (-81.566, 1.295, None),
    (-2.191, 0.574, (1.535, 55.7)),
    (-1.981, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.211, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.9045, 1.546e-01, -9.4454e-02, 6.4904e-02, -2.7069e-02, 4.7009e-03, -6.3844e-04, 0.0),
    3: (-44.218, -1.0747e-01, 3.5106e-01, -5.1795e-01, 3.9677e-01, -1.5932e-01, 2.5324e-02, 0.0),
    4: (-90.0, -1.5866e-01, 5.2869e-01, -7.601e-01, 6.1085e-01, -2.6379e-01, 4.5452e-02, 0.0),
    5: (7.7142, -1.7228e-01, 3.6196e-01, -3.723e-01, 2.2842e-01, 8.9464e-02, -1.458e-01, 0.0),
    6: (90.0, -1.5535e-01, 2.0296e-01, -2.1467e-02, 1.7138e-02, -1.8339e-03, -2.1839e-02, 0.0),
    7: (44.987, -1.6783e-01, 3.2392e-01, -1.4857e-01, -5.8141e-02, 2.4198e-01, -1.2917e-01, 0.0),
    8: (-17.079, -1.8348e-01, 4.9498e-01, -5.5496e-01, 2.8088e-01, 3.4737e-02, -5.4281e-02, 0.0),
    9: (78.141, -1.3526e-01, 4.0617e-01, -5.6188e-01, 3.9907e-01, -1.5382e-01, 2.4929e-02, 0.0),
    10: (-90.0, -2.1676e-01, 1.692e-01, -1.0106e-01, 2.1522e-02, -5.0748e-03, -6.6389e-04, 0.0),
    11: (-90.0, -1.1288e-01, 7.7021e-02, -5.5088e-02, 3.4946e-02, -1.4933e-02, 3.5282e-03, -3.541e-04),
    12: (0.094284, -8.6239e-02, 1.0171e-01, -6.0652e-02, 1.9136e-02, -2.9651e-03, 1.9584e-04, -8.1719e-07),
    13: (-8.8964, -1.2045e-01, 8.7791e-02, -4.0871e-02, 9.7521e-03, -1.1901e-03, 4.9101e-05, 2.4935e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488808B1/embodiment-5")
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

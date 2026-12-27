"""US9341820B2/embodiment-4: camera lens, 5 elements, 10.11 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.11 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.385, 2.361, (1.544, 55.9)),  # 1
    (-16.427, 0.543, None),
    (INF, 0.561, None),  # 3: stop
    (-2.174, 0.6, (1.639, 23.5)),
    (4.789, 0.105, None),  # 5
    (3.265, 0.738, (1.639, 23.5)),
    (-14.998, 0.05, None),
    (2.596, 1.034, (1.544, 55.9)),
    (25.969, 0.194, None),
    (-8.17, 0.615, (1.544, 55.9)),  # 10
    (8.955, 0.5, None),
    (INF, 5.5, (1.517, 64.2)),
    (INF, 0.628, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.60042, 5.9943e-04, -5.3523e-05, 1.3462e-05, -7.6268e-06, 1.0837e-06, -7.4673e-08, 0.0),
    2: (18.67, 6.4884e-03, -1.4506e-03, 1.1847e-04, -1.3374e-06, -1.4656e-06, 1.1476e-07, 0.0),
    4: (-7.9811, 1.7403e-02, -1.1231e-02, 4.6601e-03, -1.2573e-03, 2.0449e-04, -1.8262e-05, 6.7279e-07),
    5: (-1.2564, -4.3331e-02, 4.9297e-03, -3.3297e-04, 0.0, 0.0, 0.0, 0.0),
    6: (-4.4191, -8.7347e-02, 1.7841e-02, -1.3101e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-12.39, -3.7665e-02, 1.9182e-02, -6.2046e-03, 1.6589e-03, -2.7381e-04, 2.4736e-05, -9.6266e-07),
    8: (-10.948, 1.4321e-02, 4.2552e-03, -5.3919e-03, 2.1673e-03, -5.5995e-04, 7.8974e-05, -4.3616e-06),
    9: (20.0, -1.5038e-02, 1.148e-02, -5.539e-03, 3.1606e-03, -1.1206e-03, 1.8783e-04, -1.1723e-05),
    10: (5.8004, -5.6296e-03, 1.6189e-02, -9.0573e-03, 4.2098e-03, -1.1645e-03, 1.6479e-04, -9.2173e-06),
    11: (-90.0, 2.0031e-02, -4.7042e-03, 2.8878e-04, 1.2103e-04, -2.4192e-05, 1.3037e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-4")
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

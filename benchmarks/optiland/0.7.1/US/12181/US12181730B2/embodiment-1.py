"""US12181730B2/embodiment-1: telephoto lens, 5 elements, 11.89 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 11.89 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.602, 1.648, (1.534, 55.9)),  # 1
    (-7.91, 0.074, None),
    (100.0, 0.511, (1.584, 30.2)),
    (2.169, 0.612, None),
    (INF, 0.104, None),  # 5: stop
    (-37.408, 0.958, (1.548, 46)),
    (-4.939, 0.1, None),
    (11.211, 0.495, (1.686, 18.4)),
    (10.577, 0.078, None),
    (INF, -0.048, None),  # 10
    (1.825, 0.412, (1.642, 22.5)),
    (1.652, 1.68, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.651, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.28903, -1.0557e-03, -8.8509e-06, -1.848e-05, -4.4033e-06, 0.0, 0.0, 0.0),
    2: (0.0, 1.4272e-02, -3.2261e-03, 4.9003e-04, -2.1556e-05, -2.1151e-06, 0.0, 0.0),
    3: (-90.0, -2.8952e-02, 7.2951e-03, -8.0645e-04, 5.3246e-05, -5.2081e-06, 1.8079e-07, 0.0),
    4: (-0.60336, -3.8479e-02, 1.7085e-03, 2.0215e-03, -7.7949e-04, 1.6649e-04, -1.6434e-05, 0.0),
    6: (0.0, 3.3615e-02, -1.734e-02, 5.0312e-03, -1.0841e-03, 2.357e-04, -2.3575e-05, 0.0),
    7: (-2.1364, 3.4385e-02, -2.4925e-02, 1.1937e-02, -3.7374e-03, 6.9177e-04, -5.3702e-05, 0.0),
    8: (28.35, 3.7909e-02, -3.4375e-02, 1.6042e-02, -4.8894e-03, 6.1588e-04, 3.5172e-06, -7.2756e-06),
    9: (27.343, -1.5341e-02, -1.1782e-02, 8.2725e-03, -3.732e-03, 7.4613e-04, -4.5559e-05, -3.4236e-06),
    11: (-0.36697, -1.0585e-01, -4.0617e-03, 8.95e-03, -2.9114e-03, 4.0367e-04, 8.3419e-06, -6.1353e-06),
    12: (-1.0849, -6.9426e-02, -6.9548e-03, 1.3537e-02, -5.0652e-03, 9.2974e-04, -7.167e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12181730B2/embodiment-1")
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

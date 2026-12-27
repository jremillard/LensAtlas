"""US10895718B2/embodiment-2: wide-angle lens, 7 elements, 4.3 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.3 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.257, 0.292, (1.545, 56.1)),  # 1
    (-3.279, 0.03, None),
    (1.912, 0.448, (1.544, 56)),
    (2.688, 0.17, None),
    (INF, 0.192, None),  # 5: stop
    (200.0, 0.796, (1.545, 56.1)),
    (-2.546, 0.41, None),
    (-2.439, 0.441, (1.669, 19.4)),
    (-5.579, 0.416, None),
    (-3.461, 0.524, (1.585, 32.9)),  # 10
    (-8.901, 0.033, None),
    (5.355, 0.778, (1.544, 56)),
    (-2.161, 0.161, None),
    (2.115, 0.564, (1.545, 56.1)),
    (0.912, 0.8, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.432, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-26.215, 1.062e-02, 3.0188e-03, -2.6703e-05, -2.1649e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-24.094, 1.2148e-02, 7.5682e-03, -1.5025e-03, 4.7637e-04, -4.8781e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-1.1853, -2.7975e-02, 2.8097e-02, -1.1782e-02, 9.8617e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.3612, -8.4669e-02, 4.9923e-02, -4.5562e-02, 1.324e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (90.0, -3.7283e-02, -1.5128e-02, -1.0551e-02, -5.6388e-03, -3.7299e-03, 0.0, 0.0, 0.0, 0.0),
    7: (1.2075, -4.9936e-02, -6.9631e-03, -2.6404e-03, 3.9218e-03, -3.3408e-03, 0.0, 0.0, 0.0, 0.0),
    8: (0.54816, -7.2716e-02, -2.1031e-02, 4.6334e-02, -2.8101e-02, 1.3832e-02, -3.031e-03, 0.0, 0.0, 0.0),
    9: (1.4314, -3.46e-02, 4.663e-02, -7.955e-02, 7.9116e-02, -4.7193e-02, 1.677e-02, -3.2441e-03, 2.6483e-04, 0.0),
    10: (-14.625, -1.045e-01, 1.9887e-01, -1.7914e-01, 8.9273e-02, -2.595e-02, 4.0461e-03, -2.5786e-04, 0.0, 0.0),
    11: (1.1006, -1.8064e-01, 1.7004e-01, -1.0324e-01, 3.9847e-02, -9.6584e-03, 1.4404e-03, -1.2095e-04, 4.354e-06, 0.0),
    12: (-51.404, 8.3882e-02, -3.3551e-02, -1.7734e-03, 3.7369e-03, -1.136e-03, 1.8059e-04, -1.6337e-05, 7.9262e-07, -1.603e-08),
    13: (-4.3354, 2.9762e-01, -1.6794e-01, 5.2676e-02, -1.0947e-02, 1.5087e-03, -1.3321e-04, 7.1406e-06, -2.0919e-07, 2.537e-09),
    14: (-0.91196, -8.881e-02, 7.1352e-03, -5.6564e-04, 3.2495e-04, -7.1166e-05, 7.3668e-06, -4.1049e-07, 1.1999e-08, -1.4527e-10),
    15: (-3.7706, -4.0043e-02, 6.6747e-03, -1.5738e-03, 3.69e-04, -5.2881e-05, 4.3852e-06, -2.0929e-07, 5.3731e-09, -5.7718e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-2")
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

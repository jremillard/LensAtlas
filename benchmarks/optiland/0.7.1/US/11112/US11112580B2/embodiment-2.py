"""US11112580B2/embodiment-2: miniature camera lens, 8 elements, 6.66 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.66 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.908, None),  # 1: stop
    (2.841, 1.264, (1.544, 56)),
    (19.635, 0.035, None),
    (11.306, 0.259, (1.65, 21.8)),
    (5.078, 0.428, None),  # 5
    (INF, 0.168, None),
    (11.034, 0.313, (1.686, 18.4)),
    (8.409, 0.101, None),
    (INF, 0.054, None),
    (79.224, 0.618, (1.55, 49)),  # 10
    (-13.503, 0.123, None),
    (INF, 0.41, (1.544, 56)),
    (-105.836, 0.569, None),
    (-62.361, 0.466, (1.559, 40.4)),
    (9.845, 0.051, None),  # 15
    (2.208, 0.539, (1.544, 56)),
    (4.786, 1.16, None),
    (-10.69, 0.553, (1.544, 56)),
    (4.666, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.005472, -1.6425e-03, 2.3585e-03, -1.5689e-03, 6.3668e-04, -1.5572e-04, 2.1748e-05, -1.4494e-06, 0.0, 0.0),
    3: (5.2868, -1.6114e-02, 1.4588e-02, -6.2291e-03, 1.3899e-03, -1.4131e-04, 3.8695e-06, 0.0, 0.0, 0.0),
    4: (5.9462, -1.9928e-02, 1.5089e-02, -5.1354e-03, 8.3183e-04, -1.2176e-05, -4.0489e-06, 0.0, 0.0, 0.0),
    5: (0.31103, -6.6451e-03, 6.4721e-03, -4.1564e-03, 2.2968e-03, -7.0814e-04, 9.5719e-05, 0.0, 0.0, 0.0),
    7: (10.872, -2.1774e-02, -7.5141e-03, 6.9861e-03, -4.691e-03, 1.4346e-03, -1.4856e-04, 0.0, 0.0, 0.0),
    8: (6.9434, -1.2543e-02, -1.9225e-02, 1.9039e-02, -1.0814e-02, 3.0119e-03, -3.2384e-04, 5.4063e-06, 0.0, 0.0),
    10: (0.0, 1.5868e-02, -3.8438e-02, 3.8107e-02, -2.0612e-02, 5.8434e-03, -8.0461e-04, 4.2587e-05, 0.0, 0.0),
    11: (27.761, 6.4401e-02, -9.8805e-02, 7.0408e-02, -2.8898e-02, 6.6987e-03, -8.1795e-04, 4.1594e-05, 0.0, 0.0),
    12: (0.0, 8.836e-02, -1.1582e-01, 6.9777e-02, -2.3942e-02, 4.3434e-03, -3.5175e-04, 7.1215e-06, 0.0, 0.0),
    13: (29.321, 3.6623e-02, -4.0316e-02, 1.4267e-02, -8.9895e-04, -1.04e-03, 3.4254e-04, -4.1619e-05, 1.7932e-06, 0.0),
    14: (0.0, 4.2289e-02, -2.74e-02, 8.806e-03, -2.5439e-03, 6.2218e-04, -1.0614e-04, 9.8176e-06, -3.5336e-07, 0.0),
    15: (2.1145, -2.6927e-02, -3.3306e-04, 4.7378e-03, -3.9829e-03, 1.5816e-03, -3.4606e-04, 4.2986e-05, -2.8463e-06, 7.8081e-08),
    16: (-1.0, -4.1678e-02, 2.9611e-03, -1.6791e-03, -3.8033e-06, 1.9829e-04, -5.3889e-05, 6.2934e-06, -3.4691e-07, 7.3577e-09),
    17: (0.0, 3.4946e-02, -2.9271e-02, 7.9017e-03, -1.3345e-03, 1.5571e-04, -1.2936e-05, 7.3673e-07, -2.5174e-08, 3.7763e-10),
    18: (0.0, -3.827e-02, 2.0882e-03, 3.5181e-04, 4.2782e-07, -9.8171e-06, 1.2369e-06, -7.0336e-08, 1.9949e-09, -2.2977e-11),
    19: (-0.78182, -3.9717e-02, 5.3102e-03, -7.0552e-04, 7.912e-05, -5.4382e-06, 1.7289e-07, 2.7955e-10, -1.5217e-10, 2.6284e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-2")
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

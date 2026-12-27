"""US11630289B2/embodiment-2: telephoto lens, 5 elements, 8.3 mm, f/3.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 8.3 / 3.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.414, None),  # 1
    (9.844, 2.2, (1.639, 23.5)),
    (-15.94, 1.97, None),
    (-58.482, 0.71, (1.65, 21.8)),
    (2.792, 5.034, None),  # 5
    (INF, -0.37, None),  # 6: stop
    (3.299, 2.027, (1.569, 71.3)),
    (-9.634, 2.767, None),
    (-4.161, 2.8, (1.701, 14.8)),
    (-4.187, 0.05, None),  # 10
    (8.37, 0.706, (1.544, 56)),
    (4.119, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.144, 1.1343e-03, -4.3882e-05, 5.6591e-06, -2.3459e-07, 0.0, 0.0, 0.0),
    3: (-12.164, 4.5782e-03, -4.2809e-04, 4.9721e-05, -3.9202e-06, 1.1627e-07, 0.0, 0.0),
    4: (90.0, -6.1112e-03, -1.0422e-03, 5.1482e-04, -8.9962e-05, 6.2505e-07, 1.089e-06, 0.0),
    5: (-0.3966, -1.9055e-02, -1.1592e-03, 1.8142e-03, -8.2999e-04, 1.9367e-04, -1.8211e-05, 0.0),
    7: (1.8245, -5.5965e-03, -2.6679e-03, 2.3114e-03, -1.574e-03, 4.7261e-04, -6.2386e-05, 0.0),
    8: (-1.6278, 8.5408e-03, -8.6474e-04, 2.05e-03, -1.085e-03, 3.0891e-04, -2.9893e-05, 0.0),
    9: (0.40028, 1.5154e-02, -4.0856e-03, 2.962e-03, -1.6111e-03, 5.7328e-04, -1.0918e-04, 9.076e-06),
    10: (0.2117, 2.6656e-03, -2.8539e-03, 3.035e-03, -1.8618e-03, 6.5153e-04, -1.1641e-04, 8.2554e-06),
    11: (-27.724, -4.9761e-02, -1.401e-03, 3.3701e-03, -1.7942e-03, 4.9744e-04, -5.5854e-05, -3.948e-07),
    12: (-8.3275, -4.7982e-02, 6.7439e-03, -7.3148e-04, 7.6516e-05, -2.2494e-05, 5.4062e-06, -6.2228e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11630289B2/embodiment-2")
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

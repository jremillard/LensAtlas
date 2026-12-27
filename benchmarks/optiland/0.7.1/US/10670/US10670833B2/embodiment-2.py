"""US10670833B2/embodiment-2: wide-angle lens, 6 elements, 1.86 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.86 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.432, 2.977, (1.518, 59)),  # 1
    (3.041, 2.667, None),
    (36.436, 4.0, (1.614, 26)),
    (-5.224, 0.129, None),
    (INF, 0.751, None),  # 5: stop
    (-24.39, 0.47, (1.66, 20.4)),
    (3.287, 0.3, None),
    (6.925, 1.402, (1.534, 55.9)),
    (212.185, 0.14, None),
    (2.033, 2.7, (1.534, 55.9)),  # 10
    (-2.303, 0.341, None),
    (-1.156, 1.551, (1.66, 20.4)),
    (-1.281, 0.6, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.028, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (65.468, 3.1956e-03, -1.2762e-04, -1.7534e-06, 0.0, 0.0),
    4: (0.18446, -1.3293e-04, 2.6523e-05, 7.2117e-05, 0.0, 0.0),
    6: (99.0, -2.7229e-02, -1.6559e-01, 2.8519e-01, -2.0923e-01, 5.5404e-02),
    7: (-0.17489, -7.191e-02, -6.1994e-03, 2.6357e-02, -1.2994e-02, 1.9257e-03),
    8: (-31.045, 1.9421e-02, -1.8725e-02, 8.6501e-03, -1.7691e-03, 1.3089e-04),
    9: (-99.0, -8.3201e-02, 3.0619e-02, -9.6767e-03, 1.7299e-03, -1.13e-04),
    10: (-6.6288, -2.4662e-02, 7.9531e-03, -2.9509e-03, 4.8228e-04, -2.5993e-05),
    11: (-0.42927, 2.6186e-02, -8.2197e-03, 1.9777e-03, -2.4709e-04, 1.3761e-05),
    12: (-2.5908, 2.4051e-02, -6.4991e-03, 1.4859e-03, -2.0889e-04, 1.1422e-05),
    13: (-1.8553, 3.8883e-02, -2.7198e-03, -9.6938e-05, 5.2329e-06, 7.9462e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670833B2/embodiment-2")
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

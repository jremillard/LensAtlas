"""US10197772B2/embodiment-4: miniature camera lens, 5 elements, 5.46 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.46 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.118, 1.0, (1.624, 47.1)),  # 1
    (4.036, 3.165, None),
    (-6.463, 1.308, (1.639, 23.5)),
    (-7.743, 0.156, None),
    (34.494, 5.0, (1.658, 50.9)),  # 5
    (-5.721, 0.365, None),
    (INF, 3.169, None),  # 7: stop
    (16.763, 1.978, (1.534, 55.9)),
    (-2.494, 0.229, None),
    (-1.708, 0.878, (1.639, 23.5)),  # 10
    (-4.091, 2.011, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 3.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-32.23, -1.349e-03, 3.5058e-05, 0.0, 0.0),
    2: (0.037074, -2.318e-03, -9.8229e-05, 0.0, 0.0),
    3: (-0.56011, 2.0429e-03, -3.3147e-06, 0.0, 0.0),
    4: (0.83316, 4.5016e-03, 8.3347e-05, 0.0, 0.0),
    5: (15.854, 1.3789e-03, -3.7333e-05, 0.0, 0.0),
    6: (-0.06332, 4.6908e-04, -2.5934e-06, 0.0, 0.0),
    8: (0.54452, 3.3761e-03, -1.4e-04, 9.0097e-07, 9.2144e-08),
    9: (-7.996, 3.8903e-03, -2.0975e-03, 2.7676e-04, -8.8743e-06),
    10: (-5.4337, 1.5708e-03, -1.1097e-03, 1.9045e-04, -6.5813e-06),
    11: (-23.438, 1.3413e-03, 4.0165e-04, -1.4768e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-4")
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

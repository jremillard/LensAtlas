"""US12411312B2/embodiment-5: miniature camera lens, 2 elements, 0.6 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.6 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (0.259, 0.208, (1.641, 19.452)),
    (0.3755, 0.095, None),
    (INF, 0.03, None),
    (1.9228, 0.197, (1.655, 18.4)),  # 5
    (-1.285, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-1.39715, 5.15938e+00, 1.2878e+03, -1.60422e+05, 1.25021e+07, -6.09499e+08, 1.90982e+10, -3.80944e+11, 4.63087e+12, -3.0781e+13, 8.38553e+13, 0.0),
    3: (-1.52259, 7.09038e+01, -2.87711e+04, 8.32732e+06, -1.44816e+09, 1.60223e+11, -1.14968e+13, 5.32278e+14, -1.53094e+16, 2.48172e+17, -1.72632e+18, 0.0),
    5: (-52.1809, -5.31128e+01, 1.88157e+04, -4.21743e+06, 5.73931e+08, -5.06221e+10, 2.97254e+12, -1.16899e+14, 3.02993e+15, -4.94165e+16, 4.56648e+17, -1.80852e+18),
    6: (-25.2039, 1.86632e+00, -6.24199e+02, 5.85432e+04, -4.01487e+06, 1.75395e+08, -5.00558e+09, 9.3924e+10, -1.14123e+12, 8.54961e+12, -3.52438e+13, 5.89442e+13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411312B2/embodiment-5")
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

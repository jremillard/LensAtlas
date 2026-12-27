"""US11125976B2/embodiment-7: wide-angle lens, 4 elements, 1.11 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.11 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.386, 0.287, (1.545, 56.1)),  # 1
    (-2.686, 0.308, None),
    (INF, 0.079, None),  # 3: stop
    (-4.619, 0.365, (1.544, 56)),
    (-0.925, 0.04, None),  # 5
    (INF, 0.04, None),
    (-12.95, 0.65, (1.534, 55.9)),
    (-0.534, 0.03, None),
    (1.878, 0.284, (1.66, 20.4)),
    (0.55, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.231, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-34.507, 4.4099e-01, -3.1124e-01, -8.8373e-01, 3.1487e+00, -4.0555e+00, 2.4307e+00, -5.6064e-01),
    2: (-16.397, 2.2466e+00, -8.6774e+00, 1.5787e+01, 3.7873e+01, -2.3943e+02, 4.262e+02, -2.6385e+02),
    4: (-45.872, -1.8016e-03, -3.5757e+01, 5.6097e+02, -4.8558e+03, 1.5325e+04, 0.0, 0.0),
    5: (-1.7973, 2.3442e+00, -6.5438e+01, 8.1145e+02, -6.3086e+03, 2.8631e+04, -6.9957e+04, 7.0929e+04),
    7: (82.356, 2.0545e+00, -1.8325e+01, 1.0429e+02, -3.841e+02, 8.6915e+02, -1.0628e+03, 5.3561e+02),
    8: (-3.445, 7.1402e-01, -1.0896e+01, 5.0482e+01, -1.4386e+02, 2.7076e+02, -3.18e+02, 1.853e+02),
    9: (-15.788, 5.3584e-01, -1.4394e+01, 5.8257e+01, -1.5572e+02, 2.4786e+02, -1.8934e+02, 4.8153e+01),
    10: (-2.4954, -1.2548e+00, 1.4633e+00, -4.3823e-01, -2.0148e+00, 3.3742e+00, -2.1172e+00, 4.8148e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125976B2/embodiment-7")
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

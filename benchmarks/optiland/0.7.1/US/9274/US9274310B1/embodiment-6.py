"""US9274310B1/embodiment-6: miniature camera lens, 3 elements, 1.976 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.976 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.13, 0.3, (1.544, 55.9)),  # 1: stop
    (3.22, 0.4, None),
    (-1.56, 0.83, (1.544, 55.9)),
    (-0.56, 0.03, None),
    (1.01, 0.26, (1.642, 22)),  # 5
    (0.46, 0.35, None),
    (INF, 0.61, (1.517, 64.2)),
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.905, 9.957e-01, -2.2983e+00, 6.0966e+00, -6.5364e+00, 1.8006e+00, 2.8817e-02, 0.0),
    2: (15.108, 7.7477e-02, -4.3942e-02, 2.2304e+00, -6.8565e+00, 1.5178e+01, -6.346e+00, 0.0),
    3: (-0.82784, -1.7217e-01, -1.6004e+00, 2.0503e+00, -9.6883e-01, 4.2265e+00, -1.3111e+00, 0.0),
    4: (-0.79302, 8.3617e-01, -1.5997e+00, 1.3744e+00, 4.8172e-01, -2.3158e+00, 1.9534e+00, 0.0),
    5: (-21.839, -1.6896e-01, -2.0626e-01, 4.0391e-01, -2.011e-01, 2.0472e-02, -2.1246e-04, 0.0),
    6: (-4.7611, -2.5752e-01, 2.0412e-01, -1.3181e-01, 6.9668e-02, -2.2831e-02, 2.659e-03, 3.3931e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9274310B1/embodiment-6")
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

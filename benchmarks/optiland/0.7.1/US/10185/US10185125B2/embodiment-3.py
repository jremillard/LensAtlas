"""US10185125B2/embodiment-3: miniature camera lens, 5 elements, 2.6 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.6 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.247, 0.368, (1.545, 56)),  # 1
    (3.009, 0.075, None),
    (INF, 0.221, None),  # 3: stop
    (-22.664, 0.22, (1.544, 55.9)),
    (-1.632, 0.03, None),  # 5
    (-3.081, 0.23, (1.66, 20.4)),
    (6.791, 0.382, None),
    (-3.558, 0.503, (1.639, 23.5)),
    (-0.744, 0.03, None),
    (7.901, 0.444, (1.639, 23.5)),  # 10
    (0.722, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.192, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.97877, -8.3236e-02, -6.8916e-02, 1.8581e-03, -9.8e-01, 1.5029e+00, -1.7428e+00, 0.0),
    2: (-2.9395, -6.8666e-03, -3.3761e-01, 9.2984e-01, -3.3709e+00, 3.3271e+00, 0.0, 0.0),
    4: (16.261, -1.4655e-01, 1.1784e-01, -3.2949e+00, 8.8277e+00, -1.7027e+01, 1.1796e+01, 0.0),
    5: (1.1168, -3.6058e-01, 2.1985e+00, -1.0132e+01, 1.7367e+01, -1.2532e+01, 0.0, 0.0),
    6: (11.838, -8.0985e-01, 3.3605e+00, -1.3211e+01, 2.6903e+01, -3.0107e+01, 1.5736e+01, 0.0),
    7: (-36.637, -5.3261e-01, 1.2973e+00, -4.0096e+00, 7.4993e+00, -8.5163e+00, 4.3917e+00, 0.0),
    8: (-59.003, -1.2049e-01, 7.2004e-01, -4.197e+00, 1.0313e+01, -1.3214e+01, 8.3813e+00, -2.0572e+00),
    9: (-5.8908, -5.3586e-01, 1.3673e+00, -3.3208e+00, 4.8338e+00, -3.6215e+00, 1.3314e+00, -1.9214e-01),
    10: (-21.878, -3.8829e-01, -3.7077e-01, 1.1465e+00, -1.0126e+00, 4.5113e-01, -1.045e-01, 1.0041e-02),
    11: (-5.8752, -3.0292e-01, 2.633e-01, -1.6862e-01, 7.2717e-02, -2.0018e-02, 3.1339e-03, -2.1303e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-3")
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

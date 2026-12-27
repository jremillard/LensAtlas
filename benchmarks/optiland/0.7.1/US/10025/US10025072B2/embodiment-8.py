"""US10025072B2/embodiment-8: wide-angle lens, 6 elements, 2.64 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.64 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.077, None),  # 1: stop
    (1.518, 0.391, (1.545, 56)),
    (3.642, 0.18, None),
    (22.08, 0.366, (1.544, 55.9)),
    (-3.491, -0.2, None),  # 5
    (INF, 0.365, None),
    (-2.687, 0.25, (1.66, 20.4)),
    (-16.95, 0.102, None),
    (-1.86, 0.47, (1.544, 55.9)),
    (-0.646, 0.03, None),  # 10
    (-1.029, 0.3, (1.639, 23.5)),
    (-1.079, 0.03, None),
    (1.65, 0.42, (1.544, 55.9)),
    (0.592, 0.65, None),
    (INF, 0.175, (1.517, 64.2)),  # 15
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.3107, -7.7362e-02, -6.3465e-01, 4.8446e+00, -2.486e+01, 5.924e+01, -5.7298e+01, 0.0),
    3: (-50.751, 2.6838e-02, -7.3598e-01, 1.4763e+00, -6.2637e+00, 9.3229e+00, -8.8763e+00, 0.0),
    4: (-33.676, -2.6954e-01, 4.1394e-01, -8.4159e+00, 3.3983e+01, -8.0356e+01, 6.7577e+01, 0.0),
    5: (-1.5304, -2.2916e-01, -1.4362e+00, 4.6024e+00, -1.3023e+01, 1.879e+01, -9.8957e+00, 0.0),
    7: (-45.041, -8.405e-01, 4.817e-01, -4.4411e+00, 9.3953e+00, -9.3574e-01, -1.0726e+01, 6.5498e+00),
    8: (-40.271, -6.0893e-01, 1.4348e+00, -5.3489e+00, 1.1012e+01, -1.203e+01, 6.5936e+00, -1.3109e+00),
    9: (-3.7113, -9.3342e-01, 2.0066e+00, -2.0333e+00, 1.4775e+00, -8.404e-01, 2.9021e-01, -4.0538e-02),
    10: (-2.2169, -2.867e-01, 2.867e-01, -6.1866e-01, 2.381e+00, -2.983e+00, 1.5435e+00, -2.9189e-01),
    11: (-5.9844, 7.9471e-01, -1.0101e+00, 6.4829e-01, -2.5515e-01, 6.2735e-02, -9.8033e-03, 7.5608e-04),
    12: (-10.435, 6.6659e-01, -7.9202e-01, 4.8756e-01, -1.8177e-01, 4.0851e-02, -5.0514e-03, 2.5955e-04),
    13: (-3.1976, -8.9828e-02, -5.6615e-02, 5.4938e-02, -1.7911e-02, 2.9654e-03, -2.5137e-04, 8.6487e-06),
    14: (-4.7838, -7.3639e-02, 5.1721e-03, 4.5152e-03, -1.859e-03, 2.9627e-04, -2.0775e-05, 5.24e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-8")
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

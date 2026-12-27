"""US11215798B2/embodiment-3: miniature camera lens, 6 elements, 3.9 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.9 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.04, 0.941, (1.545, 56.1)),
    (-5.098, 0.07, None),
    (INF, -0.004, None),
    (-7.348, 0.21, (1.669, 19.5)),  # 5
    (12.24, 0.189, None),
    (2.326, 0.23, (1.587, 28.3)),
    (1.936, 0.375, None),
    (-3.979, 0.373, (1.669, 19.5)),
    (-3.787, 0.103, None),  # 10
    (1.947, 0.393, (1.544, 56)),
    (3.472, 0.397, None),
    (3.217, 0.354, (1.534, 55.9)),
    (1.292, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.451, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-7.3427, 3.5737e-02, 1.8118e-01, -1.1489e+00, 2.8289e+00, -3.9187e+00, 2.8351e+00, -8.3803e-01, 0.0, 0.0),
    3: (-71.65, -1.0507e-01, -6.6448e-02, -4.9828e-01, 1.9885e+00, -2.8472e+00, 1.8863e+00, -4.853e-01, 0.0, 0.0),
    5: (52.015, 2.7057e-01, -2.5489e-01, -3.1361e-01, 1.3364e+00, -1.3511e+00, 4.9888e-01, 0.0, 0.0, 0.0),
    6: (62.044, 1.4597e-01, 3.0117e-01, -1.0931e+00, 1.6197e+00, -1.2086e+00, 4.0601e-01, 0.0, 0.0, 0.0),
    7: (-1.3706, -4.0036e-01, 3.3854e-01, 1.378e-01, -6.7251e-01, 6.5035e-01, -2.3232e-01, 0.0, 0.0, 0.0),
    8: (-1.9916, -2.4145e-01, -3.6847e-02, 5.7195e-01, -9.1617e-01, 7.2421e-01, -2.7479e-01, 3.7462e-02, 0.0, 0.0),
    9: (-2.6126, 4.0717e-01, -7.9065e-01, 9.9424e-01, -8.3784e-01, 4.0201e-01, -1.0209e-01, 1.1053e-02, 0.0, 0.0),
    10: (-0.18237, 3.5541e-01, -7.8706e-01, 1.0954e+00, -9.8416e-01, 5.5526e-01, -1.9611e-01, 4.0562e-02, -3.7767e-03, 0.0),
    11: (-0.53301, -1.307e-02, -2.4857e-01, 3.4412e-01, -3.331e-01, 2.2207e-01, -9.9451e-02, 2.8073e-02, -4.4049e-03, 2.8817e-04),
    12: (-81.073, 9.639e-02, -1.9038e-01, 1.59e-01, -1.0664e-01, 5.3211e-02, -1.7137e-02, 3.265e-03, -3.2976e-04, 1.3351e-05),
    13: (0.43897, -4.309e-01, 2.2067e-01, -7.9545e-02, 4.0035e-02, -1.9504e-02, 5.91e-03, -1.0171e-03, 9.2243e-05, -3.4399e-06),
    14: (-1.0991, -4.3999e-01, 3.2948e-01, -1.9916e-01, 9.0571e-02, -2.8645e-02, 5.9482e-03, -7.6767e-04, 5.5697e-05, -1.7322e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

"""US10627607B2/embodiment-3: miniature camera lens, 8 elements, 2.18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.18 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (261.414, 1.066, (1.5441, 56.09)),  # 1
    (4.284, 3.564, None),
    (-6.99, 2.516, (1.65038, 21.52)),
    (-59.583, 0.1, None),
    (-64.298, 1.47, (1.68893, 31.16)),  # 5
    (-6.79, 0.1, None),
    (2.495, 1.494, (1.5441, 56.09)),
    (19.508, 0.49, None),
    (INF, 0.359, None),  # 9: stop
    (10.557, 0.975, (1.5441, 56.09)),  # 10
    (-2.146, 0.028, None),
    (-1.983, 0.431, (1.65038, 21.52)),
    (14.221, 0.114, None),
    (5.441, 0.896, (1.5348, 55.71)),
    (-3.595, 0.09, None),  # 15
    (3.419, 0.58, (1.5348, 55.71)),
    (1.473, 0.38, None),
    (INF, 0.11, (1.5168, 64.2)),
    (INF, 0.524, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.0, 4.8517e-03, -2.4714e-04, 5.9739e-06, -7.2825e-08, 3.8452e-10),
    2: (-0.6743, 6.8223e-03, 3.259e-04, -4.8115e-05, -7.3457e-07, 9.7448e-08),
    3: (0.0325, 8.2522e-05, 1.6384e-05, 7.0619e-07, 0.0, 0.0),
    4: (0.0, 6.1772e-05, -6.0593e-06, 0.0, 0.0, 0.0),
    5: (25.0, 2.3749e-04, 7.9003e-07, 0.0, 0.0, 0.0),
    6: (-5.126, 1.0485e-05, -7.8406e-05, 8.1716e-06, 0.0, 0.0),
    7: (-0.1978, -1.1562e-03, -7.9473e-04, -1.2666e-04, -1.0597e-04, 0.0),
    8: (10.0146, -5.8055e-03, -4.3091e-03, 6.3113e-04, -3.716e-05, 0.0),
    10: (-0.3538, -1.1378e-02, -5.4709e-03, 7.5514e-03, -5.4937e-03, 0.0),
    11: (2.124, -3.8563e-02, 2.068e-02, -2.0978e-02, 7.6189e-03, 0.0),
    12: (1.6201, -1.8633e-02, 1.1416e-02, -3.07e-03, 0.0, 0.0),
    13: (3.1605, -3.2938e-02, 1.1555e-02, -1.8755e-03, 2.2951e-04, 0.0),
    14: (3.8273, -1.7938e-02, -1.1994e-02, 7.8951e-04, 0.0, 0.0),
    15: (-38.0, 3.5374e-02, -2.0558e-02, 2.4617e-03, -2.767e-05, 0.0),
    16: (0.0, -7.6287e-02, 2.9064e-03, 1.2543e-03, -1.1231e-04, 0.0),
    17: (-6.5482, -3.006e-02, 2.4807e-03, -1.2536e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627607B2/embodiment-3")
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

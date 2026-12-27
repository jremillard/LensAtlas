"""US10185128B2/embodiment-2: miniature camera lens, 5 elements, 3.42 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.42 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.545, 0.613, (1.544, 55.9)),
    (10.1, 0.035, None),
    (12.886, 0.21, (1.633, 23.4)),
    (5.756, 0.396, None),  # 5
    (-100.0, 0.21, (1.671, 19.3)),
    (8.186, 0.211, None),
    (-3.307, 0.976, (1.544, 55.9)),
    (-0.716, 0.03, None),
    (10.669, 0.513, (1.534, 55.9)),  # 10
    (0.742, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.76, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.5417, 1.2741e-01, -3.1465e-02, -3.5328e-01, 9.17e-01, -1.29e+00, 6.4211e-01, 0.0),
    3: (9.6813, -5.1557e-01, 9.2083e-01, -3.6607e-01, -1.7412e+00, 2.8151e+00, -1.2861e+00, 0.0),
    4: (90.0, -4.8658e-01, 1.3358e+00, -7.2842e-01, -1.8382e+00, 3.5623e+00, -1.6719e+00, 0.0),
    5: (-10.101, -1.1097e-01, 6.1732e-01, -8.4886e-01, 7.4996e-01, -7.9608e-01, 6.9775e-01, 0.0),
    6: (-42.638, -4.407e-01, -1.4493e-01, 8.3308e-02, 8.9041e-01, -2.6969e+00, 1.6419e+00, 0.0),
    7: (-22.054, -2.7756e-01, -2.508e-01, 4.1718e-01, 3.9865e-01, -1.2768e+00, 9.9122e-01, -2.2535e-01),
    8: (-31.417, -4.9583e-02, 6.9838e-02, -1.2144e+00, 3.0429e+00, -3.2073e+00, 1.611e+00, -3.2057e-01),
    9: (-3.5461, -1.1486e-01, -1.2111e-01, 2.5426e-01, -2.9814e-01, 2.1033e-01, -6.8406e-02, 7.5645e-03),
    10: (-99.0, -8.0452e-02, -2.0337e-01, 2.78e-01, -1.645e-01, 5.2808e-02, -8.8386e-03, 6.02e-04),
    11: (-5.603, -1.0847e-01, 4.3416e-02, -1.2268e-02, 1.9402e-03, -1.3508e-04, -4.3673e-06, 9.3545e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185128B2/embodiment-2")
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

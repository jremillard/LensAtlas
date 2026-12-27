"""US8699150B1/embodiment-1: wide-angle lens, 5 elements, 0.91 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.91 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.403, 0.3, (1.544, 55.9)),  # 1
    (0.9, 0.5, None),
    (-2.751, 0.618, (1.64, 23.3)),
    (-2.29, 0.07, None),
    (INF, 0.07, None),  # 5: stop
    (6.211, 0.656, (1.544, 55.9)),
    (-0.465, 0.07, None),
    (-1.375, 0.3, (1.64, 23.3)),
    (0.972, 0.129, None),
    (-8.178, 0.687, (1.535, 55.7)),  # 10
    (-0.708, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.397, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (16.652, 2.4918e-02, 5.7328e-04, -5.9446e-06, 0.0, 0.0),
    2: (0.24499, -3.7055e-01, 1.069e-01, -3.139e-01, 0.0, 0.0),
    3: (10.597, -3.5148e-01, 4.1663e-01, 7.4288e-01, -1.6657e+00, 0.0),
    4: (11.141, -5.9368e-01, 2.0302e+00, -2.8929e+00, 1.427e-01, 6.14e-32),
    6: (-50.0, -1.5832e+00, 7.1682e+00, -9.3423e+01, 3.2903e+02, -2.1107e-04),
    7: (-0.67771, 8.098e-01, -2.1104e-01, -3.6347e+00, 4.3906e-01, 0.0),
    8: (-34.737, -2.9704e+00, 1.6208e+01, -5.1769e+01, 9.2727e+01, -7.0292e+01),
    9: (-12.057, -5.4731e-01, 1.9178e+00, -4.6215e+00, 5.4493e+00, -2.6513e+00),
    10: (-15.904, 7.7425e-01, -1.1389e+00, 6.7579e-01, 2.3617e-01, -4.7929e-01),
    11: (-1.5687, 9.1424e-02, -6.7397e-02, 1.7632e+00, -2.4032e+00, 8.9055e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8699150B1/embodiment-1")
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

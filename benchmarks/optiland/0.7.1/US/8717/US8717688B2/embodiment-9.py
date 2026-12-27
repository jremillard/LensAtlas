"""US8717688B2/embodiment-9: miniature camera lens, 5 elements, 3.16 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.16 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.263, 0.472, (1.544, 55.9)),  # 1
    (9.03, 0.03, None),
    (INF, 0.145, None),  # 3: stop
    (-3.056, 0.23, (1.64, 23.3)),
    (9.677, 0.181, None),  # 5
    (1.677, 0.382, (1.544, 55.9)),
    (5.193, 0.261, None),
    (-1.832, 0.516, (1.544, 55.9)),
    (-1.565, 0.269, None),
    (2.705, 0.663, (1.535, 56.3)),  # 10
    (1.141, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6249, 6.189e-02, 3.3571e-01, -1.5615e+00, 3.6061e+00, -4.0862e+00, 1.3279e+00),
    2: (-1.0, -7.3496e-02, 8.5074e-02, -9.1098e-02, -1.3237e+00, 2.1859e+00, -1.1136e+00),
    4: (-2.7199, 1.9066e-03, 6.5294e-01, -1.6689e+00, 1.1347e+00, 7.2879e-01, -7.665e-01),
    5: (-50.0, -1.1015e-01, 1.097e+00, -1.8651e+00, 7.9577e-01, 1.7509e+00, -1.2268e+00),
    6: (-8.7578, -1.8442e-01, 4.4257e-01, -1.8647e+00, 4.532e+00, -7.1322e+00, 4.192e+00),
    7: (1.0, -1.2019e-01, -4.4022e-01, 1.0747e+00, -1.6349e+00, 1.1338e+00, -2.5054e-01),
    8: (-0.64526, -3.3965e-02, -4.4018e-01, 5.1083e-01, 9.661e-01, -1.476e+00, 5.1416e-01),
    9: (-2.7934, -3.8391e-01, 5.6501e-01, -9.561e-01, 1.3868e+00, -9.059e-01, 2.0253e-01),
    10: (-44.6, -4.7949e-01, 2.2858e-01, 6.3241e-02, -1.1795e-01, 2.3728e-02, 7.9777e-04),
    11: (-5.2449, -2.2209e-01, 1.6572e-01, -9.1342e-02, 3.1776e-02, -6.6836e-03, 6.192e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-9")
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

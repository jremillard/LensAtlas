"""US11662551B2/embodiment-8: miniature camera lens, 4 elements, 2.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.256, None),  # 1: stop
    (0.852, 0.421, (1.544, 55.9)),
    (3.467, 0.144, None),
    (3.203, 0.166, (1.669, 19.4)),
    (1.496, 0.159, None),  # 5
    (INF, 0.192, None),
    (-5.397, 0.303, (1.669, 19.4)),
    (-3.789, 0.344, None),
    (1.308, 0.35, (1.592, 29.4)),
    (0.859, 0.3, None),  # 10
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.94288, 1.7245e-01, 4.4411e-01, -2.2665e+00, 1.2308e+01, -3.0302e+01, 3.2641e+01, 0.0, 0.0),
    3: (12.813, -2.1314e-01, 3.4514e-02, 1.2996e+00, 3.1044e+00, -3.2444e+01, 6.1845e+01, 0.0, 0.0),
    4: (-82.143, -5.2676e-01, 1.6402e+00, -7.0001e+00, 4.0904e+01, -1.294e+02, 1.6207e+02, 0.0, 0.0),
    5: (-6.5369, -4.8301e-01, 6.2861e+00, -5.6951e+01, 3.6354e+02, -1.1781e+03, 1.5328e+03, 0.0, 0.0),
    7: (-49.819, -7.8174e-01, 3.3425e+00, -1.8535e+01, 8.0868e+01, -2.5179e+02, 4.8281e+02, -4.5762e+02, 0.0),
    8: (-6.6259, -1.149e+00, 5.4504e+00, -1.9975e+01, 5.407e+01, -8.6555e+01, 7.0847e+01, -2.3037e+01, 0.0),
    9: (-10.135, -1.6448e+00, 3.1184e+00, -3.9865e+00, 4.5533e+00, -4.0407e+00, 2.2663e+00, -6.8774e-01, 8.5796e-02),
    10: (-7.1654, -9.3988e-01, 1.8102e+00, -3.0154e+00, 3.8655e+00, -3.4624e+00, 1.9833e+00, -6.4325e-01, 8.9132e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662551B2/embodiment-8")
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

"""US11307385B2/embodiment-2: wide-angle lens, 4 elements, 0.82 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.82 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.3, 0.387, (1.545, 56.1)),  # 1
    (4.505, 0.758, None),
    (INF, 0.048, None),  # 3: stop
    (1.997, 0.467, (1.534, 55.9)),
    (2.398, 0.047, None),  # 5
    (0.612, 0.52, (1.544, 56)),
    (-0.465, -0.237, None),
    (INF, 0.268, None),
    (-1.421, 0.252, (1.66, 20.4)),
    (0.909, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-23.591, 9.6033e-01, -2.0479e+00, 3.8572e+00, -4.8723e+00, 3.8257e+00, -1.6323e+00, 2.7899e-01),
    2: (52.751, 2.0063e+00, 1.615e+01, -2.9197e+02, 2.3746e+03, -1.0176e+04, 2.2559e+04, -2.0035e+04),
    4: (-32.818, -3.0645e-01, -3.8694e+00, -9.4723e+00, 3.1791e+01, -1.3654e+03, 0.0, 0.0),
    5: (-10.66, -5.3189e+00, 1.157e+01, -2.3019e+01, -5.6631e+01, 5.1078e+02, -1.2168e+03, 0.0),
    6: (-6.0078, -7.4817e-01, -3.3722e+00, -4.4766e+00, 1.9884e+01, 2.9065e+01, 0.0, 0.0),
    7: (-9.2765, 3.9044e-01, -1.4687e+01, 4.3983e+01, 5.1225e+01, -4.3911e+02, 5.4789e+02, 0.0),
    9: (-0.20758, 3.2501e+00, -7.2681e+01, 5.1304e+02, -1.8727e+03, 3.9568e+03, -4.8205e+03, 2.7018e+03),
    10: (-15.875, -1.014e+00, -1.3245e+00, 3.2284e+01, -1.2084e+02, 2.1073e+02, -1.8297e+02, 6.405e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11307385B2/embodiment-2")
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

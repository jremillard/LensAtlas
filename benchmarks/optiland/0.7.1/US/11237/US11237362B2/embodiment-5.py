"""US11237362B2/embodiment-5: wide-angle lens, 4 elements, 0.96 mm, f/2.04. Optiland 0.7.1.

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
EPD = 0.96 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.172, 0.25, (1.545, 56.1)),  # 1
    (1.221, 0.18, None),
    (INF, 0.095, None),  # 3: stop
    (-5.281, 0.838, (1.544, 56)),
    (-1.088, 0.03, None),  # 5
    (1.2, 1.008, (1.544, 56)),
    (-0.421, 0.074, None),
    (-0.3, 0.357, (1.669, 19.4)),
    (-0.673, 0.43, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 2.2278e+00, -1.1346e+01, 7.7001e+01, -3.9937e+02, 1.2899e+03, -2.23e+03, 1.554e+03, 0.0, 0.0),
    2: (0.0, -1.5614e+00, 5.5269e+02, -2.3588e+04, 5.7614e+05, -8.308e+06, 6.9689e+07, -3.1086e+08, 5.6452e+08, 0.0),
    4: (0.0, 7.414e-01, 7.7492e+00, -4.2029e+01, 6.6424e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.012e+00, 6.2422e+00, -2.6803e+01, 6.8645e+01, -8.23e+01, 3.7724e+01, 0.0, 0.0, 0.0),
    6: (-32.236, 9.2499e-01, -4.6914e+00, 2.0332e+01, -6.8215e+01, 1.5016e+02, -2.0122e+02, 1.5121e+02, -4.947e+01, 0.0),
    7: (-4.7117, -2.0957e+00, 1.7385e+01, -8.4218e+01, 2.3425e+02, -3.8508e+02, 3.6794e+02, -1.8574e+02, 3.7484e+01, 0.0),
    8: (-2.4259, -8.1548e-01, 1.2564e+01, -6.5207e+01, 1.7802e+02, -2.6508e+02, 1.8932e+02, -1.1204e+01, -6.3391e+01, 2.6103e+01),
    9: (-0.91682, 1.1386e+00, -2.2953e-01, 1.6635e+00, -1.4043e+01, 4.4274e+01, -7.1367e+01, 5.7783e+01, -1.9066e+01, 5.5543e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-5")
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

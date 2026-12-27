"""US8941933B2/embodiment-1: miniature camera lens, 4 elements, 1.48 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.48 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (0.6, 0.291, (1.544, 55.9)),
    (3.711, 0.166, None),
    (-1.141, 0.19, (1.64, 23.3)),
    (5.379, 0.059, None),  # 5
    (4.46, 0.238, (1.535, 55.7)),
    (-0.686, 0.025, None),
    (0.9, 0.233, (1.544, 55.9)),
    (0.409, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.35292, -3.9441e-01, -2.1419e+00, 4.7866e+01, -4.6317e+02, 0.0, 0.0, 0.0),
    3: (90.0, -6.3144e-01, -2.2005e+01, 2.789e+02, -1.8152e+03, 0.0, 0.0, 0.0),
    4: (-90.0, -1.2954e+01, 2.0875e+02, -2.7381e+03, 2.1369e+04, -7.1807e+04, 0.0, 0.0),
    5: (-56.836, -5.9047e+00, 3.4038e+01, -1.7832e+02, 1.0565e+03, -2.0692e+03, 0.0, 0.0),
    6: (-90.0, 3.1493e+00, -9.7888e+01, 1.5476e+03, -1.5843e+04, 9.4902e+04, -3.0495e+05, 4.032e+05),
    7: (-9.9597, -4.0292e-02, 2.6866e+01, -1.8256e+02, 4.9556e+02, -6.3994e+02, 3.6853e+02, -7.5129e+01),
    8: (-1.2072, -6.6e+00, 3.3649e+01, -7.3181e+01, 1.7092e+01, 1.6451e+02, -1.9572e+02, 4.1705e+01),
    9: (-5.4963, -3.1616e+00, 1.3851e+01, -4.5086e+01, 1.0343e+02, -1.5459e+02, 1.2742e+02, -4.2197e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8941933B2/embodiment-1")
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

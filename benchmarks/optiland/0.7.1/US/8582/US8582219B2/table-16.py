"""US8582219B2/table-16: miniature camera lens, 3 elements, 1.26 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.26 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (-58.4112, 0.482, (1.543, 56.5)),
    (-0.46491, 0.284, None),
    (-0.27646, 0.25, (1.632, 23.4)),
    (-0.89961, 0.238, None),  # 5
    (0.50997, 0.48, (1.543, 56.5)),
    (2.66414, 0.14, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.115, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-100.0, -1.27147e+00, -3.16407e+01, 8.42506e+02, 2.16702e+03, -5.20566e+05, 5.76484e+06, -3.82036e+04),
    3: (0.0, 5.81339e-01, 1.08527e+00, 7.428e+01, -7.38572e+02, 2.25567e+03, 5.58171e+01, 0.0),
    4: (-0.800726, 2.26656e+00, 2.37377e+01, 1.00362e+01, -8.73665e+02, 1.21597e+03, 1.44217e+04, 0.0),
    5: (1.52392, -3.26781e+00, 4.09856e+01, -2.32916e+02, 7.70456e+02, -4.51645e+02, -4.27814e+03, 8.60071e+03),
    6: (-3.68801, -5.94567e-01, 4.52275e+00, -1.4606e+01, 1.86838e+01, -8.77288e+00, -2.82976e+01, 1.10873e+01),
    7: (4.32393, -1.30133e-01, 1.93023e+00, -6.4513e+00, -1.20764e+00, 2.28998e+01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8582219B2/table-16")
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

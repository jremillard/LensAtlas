"""US9442268B2/embodiment-9: miniature camera lens, 3 elements, 1.83 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.83 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (0.727, 0.36, (1.544, 55.9)),
    (5.739, 0.192, None),
    (-0.716, 0.23, (1.64, 23.3)),
    (-1.002, 0.31, None),  # 5
    (0.833, 0.315, (1.544, 55.9)),
    (0.682, 0.2, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.41142, -4.0899e-01, 5.4582e+00, -9.752e+01, 6.5617e+02, -1.8384e+03, 0.0, 0.0),
    3: (52.284, -8.1136e-01, -1.8293e+00, 7.4055e+00, -1.76e+02, 2.7093e+02, 4.0588e+02, 0.0),
    4: (0.62356, -5.1432e-01, -2.7257e+00, 1.054e+02, -4.0829e+02, -2.7289e+01, -1.4095e+00, 6.1092e-01),
    5: (2.638, -6.7133e-01, 9.5694e+00, -8.8113e+00, 1.1917e+02, -3.4371e+02, 0.0, 0.0),
    6: (-2.7816, -2.1942e+00, 4.7232e+00, -7.0657e+00, 6.638e+00, -2.555e+00, 0.0, 0.0),
    7: (-4.0543, -1.1362e+00, 1.9954e+00, -2.6424e+00, 1.5444e+00, 5.6994e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442268B2/embodiment-9")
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

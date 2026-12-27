"""US10859799B2/embodiment-4: miniature camera lens, 3 elements, 8.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.62, None),  # 1: stop
    (5.049001223, 1.5, (1.544, 55.96)),
    (21.85190892, 3.47, None),
    (-2.971036101, 0.691, (1.515, 56.55)),
    (-4.009141336, 0.025, None),  # 5
    (2.502801016, 2.004, (1.544, 55.96)),
    (2.778306184, 1.802, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.5585149, -1.549583e-04, 6.70244e-05, -9.257315e-05, 2.867918e-05, -5.355978e-06, 5.019001e-07, -1.968449e-08),
    3: (0.000000002143368, 2.542572e-04, -1.839206e-04, 1.993386e-05, -7.396902e-06, 7.914769e-07, -4.268271e-08, 2.73578e-10),
    4: (0.0, 7.460809e-02, -2.733871e-02, 9.120115e-03, -2.006444e-03, 2.787009e-04, -2.182783e-05, 7.36231e-07),
    5: (0.0000002883361, 3.293348e-02, -1.457881e-02, 5.880465e-03, -1.438779e-03, 2.141868e-04, -1.763631e-05, 6.077748e-07),
    6: (-0.2551642, -3.304816e-02, 2.540543e-03, -1.748594e-05, -8.58558e-05, 9.921635e-06, 2.643343e-08, -6.052445e-08),
    7: (-2.52452, -4.835639e-03, -7.236738e-04, 2.66379e-04, -5.847938e-05, 7.343441e-06, -5.466306e-07, 1.837587e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10859799B2/embodiment-4")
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

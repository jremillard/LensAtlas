"""US10908391B2/embodiment-3: miniature camera lens, 4 elements, 1.82 mm, f/1.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 800.0
STOP = 1
EPD = 1.82 / 1.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.128, None),  # 1: stop
    (1.616, 0.483, (1.617, 23.5)),
    (4.279, 0.213, None),
    (6.859, 0.412, (1.617, 23.5)),
    (-2.981, -0.203, None),  # 5
    (INF, 0.379, None),
    (-0.549, 0.259, (1.617, 23.5)),
    (-0.697, 0.03, None),
    (0.755, 0.329, (1.617, 23.5)),
    (0.816, 0.5, None),  # 10
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.538, 3.4465e-02, -1.0327e-01, -2.3089e-01, 5.119e-01, -6.3797e-01, 9.6238e-02, 0.0),
    3: (-0.32727, -1.9986e-01, -1.2856e-01, -6.9671e-01, 1.8689e+00, -1.7639e+00, 5.2487e-01, 0.0),
    4: (5.2683, -3.5267e-01, 7.1607e-02, -2.1467e+00, 6.3377e+00, -8.427e+00, 3.6892e+00, 0.0),
    5: (-2.3254, -1.7158e-01, -8.8779e-01, 5.1286e-01, 3.4558e+00, -5.5776e+00, 2.3144e+00, 0.0),
    7: (-1.1743, 1.8183e+00, -1.1593e+01, 4.401e+01, -9.7015e+01, 1.2881e+02, -9.3644e+01, 2.8316e+01),
    8: (-0.59418, 5.2592e-01, -1.1826e+00, 2.4903e+00, 5.0417e+00, -2.2058e+01, 2.6602e+01, -1.0507e+01),
    9: (-7.3567, 3.9642e-01, -2.2432e+00, 5.5166e+00, -8.6605e+00, 8.0194e+00, -4.0114e+00, 8.4088e-01),
    10: (-1.0, -7.5371e-01, 1.0268e+00, -1.3955e+00, 1.2296e+00, -6.4955e-01, 1.8367e-01, -2.1355e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-3")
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

"""US10520704B2/embodiment-8: camera lens, 6 elements, 5.99 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.99 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.5, 1.4, (1.569, 56)),  # 1
    (3.722, 2.589, None),
    (-2.554, 1.0, (1.639, 23.5)),
    (-5.0, 0.1, None),
    (30.454, 2.855, (1.804, 46.5)),  # 5
    (-7.381, 0.158, None),
    (INF, -0.078, None),  # 7: stop
    (13.59, 1.5, (1.534, 55.9)),
    (-84.481, 1.391, None),
    (INF, 1.31, None),  # 10
    (8.287, 2.981, (1.534, 55.9)),
    (-2.805, 0.158, None),
    (-2.046, 0.934, (1.639, 23.5)),
    (-6.137, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.709, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.2814, 2.3404e-03, -2.3488e-05, 0.0, 0.0),
    4: (-3.6682, 2.6665e-03, 1.1512e-04, 0.0, 0.0),
    8: (-14.601, 3.6988e-04, -9.7125e-05, 5.6438e-06, 0.0),
    9: (99.0, -7.9415e-04, -1.4099e-04, 8.8427e-06, 0.0),
    11: (4.7207, -1.1079e-03, -2.3551e-04, -9.0115e-06, -1.2804e-06),
    12: (-5.3835, -9.1334e-03, 1.1873e-03, -9.0401e-05, 2.4771e-06),
    13: (-3.6565, -1.4292e-03, 4.4368e-04, -2.5842e-05, 1.0241e-06),
    14: (-23.028, 7.3098e-03, -4.1059e-04, 1.3435e-05, -1.7747e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-8")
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

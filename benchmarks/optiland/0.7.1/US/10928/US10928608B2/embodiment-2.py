"""US10928608B2/embodiment-2: wide-angle lens, 6 elements, 3.52 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.52 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.446, 0.424, (1.545, 56.1)),  # 1
    (6.832, 0.107, None),
    (INF, 0.222, None),  # 3: stop
    (-6.142, 0.523, (1.544, 56)),
    (-1.685, -0.21, None),  # 5
    (INF, 0.25, None),
    (57.458, 0.316, (1.639, 23.5)),
    (3.565, 0.261, None),
    (15.474, 0.539, (1.544, 56)),
    (4.867, 0.333, None),  # 10
    (-7.185, 1.429, (1.544, 56)),
    (-1.125, 0.04, None),
    (1.786, 0.625, (1.639, 23.5)),
    (0.841, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-5.9055, -2.9212e-04, -1.2914e-02, -6.2982e-03, -7.6216e-03, 7.2941e-03, -1.0448e-03, 0.0, 0.0, 0.0),
    2: (-6.7863, -2.7497e-02, -4.7148e-02, 5.0518e-02, -1.1433e-01, 1.459e-01, -6.1831e-02, 0.0, 0.0, 0.0),
    4: (-3.9251, -5.8532e-02, -6.5475e-02, 2.8862e-03, 8.7774e-03, -1.356e-01, 1.154e-01, 0.0, 0.0, 0.0),
    5: (-0.1271, 2.118e-02, -1.8573e-01, 2.1069e-01, -1.8851e-01, 9.0662e-02, -2.9658e-02, 0.0, 0.0, 0.0),
    7: (58.081, -8.5092e-02, -3.2344e-02, -1.3654e-01, 4.3708e-01, -6.137e-01, 4.2416e-01, -1.2253e-01, 0.0, 0.0),
    8: (-65.68, 1.6892e-02, -1.2205e-01, 1.3826e-01, -1.0944e-01, 5.7862e-02, -1.7928e-02, 2.3888e-03, 0.0, 0.0),
    9: (11.604, -1.5615e-01, 1.488e-01, -1.7121e-01, 1.3532e-01, -6.4497e-02, 1.6872e-02, -1.8155e-03, 0.0, 0.0),
    10: (-17.088, -1.1814e-01, 7.5315e-02, -4.3623e-02, 7.9937e-03, 1.5654e-03, -9.3506e-04, 1.2542e-04, 0.0, 0.0),
    11: (6.0855, -6.1424e-03, -2.815e-02, 5.1113e-02, -3.1593e-02, 3.4716e-03, 4.0749e-03, -1.841e-03, 3.0772e-04, -1.8898e-05),
    12: (-3.8635, -1.4425e-01, 1.1855e-01, -9.3811e-02, 5.884e-02, -2.4864e-02, 6.6132e-03, -1.037e-03, 8.6464e-05, -2.9319e-06),
    13: (-1.0292, -1.31e-01, 3.1285e-02, 5.9887e-03, -7.5764e-03, 2.5906e-03, -4.6985e-04, 4.8456e-05, -2.6735e-06, 6.121e-08),
    14: (-2.7892, -7.8101e-02, 3.7006e-02, -1.1207e-02, 2.1442e-03, -2.6566e-04, 2.1319e-05, -1.0736e-06, 3.0927e-08, -3.893e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-2")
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

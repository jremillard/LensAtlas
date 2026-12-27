"""US10520704B2/embodiment-7: camera lens, 6 elements, 6.08 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.08 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.397, 2.89, (1.804, 46.5)),  # 1
    (-15.455, 1.056, None),
    (-2.41, 1.0, (1.639, 23.5)),
    (-3.784, 0.08, None),
    (22.843, 2.42, (1.804, 46.5)),  # 5
    (-10.899, -0.258, None),
    (INF, 0.358, None),  # 7: stop
    (3.522, 1.008, (1.534, 55.9)),
    (3.973, 2.29, None),
    (INF, 0.231, None),  # 10
    (8.798, 3.114, (1.534, 55.9)),
    (-2.564, 0.182, None),
    (-1.778, 1.03, (1.639, 23.5)),
    (-4.34, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),  # 15
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.995, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.0043, 2.915e-03, -6.1768e-05, 0.0, 0.0),
    4: (-1.9369, 3.9879e-03, -5.8884e-05, 0.0, 0.0),
    8: (-0.88468, -2.4779e-03, -2.7146e-06, 0.0, 0.0),
    9: (0.23993, -5.069e-03, -1.4755e-04, 0.0, 0.0),
    11: (4.8852, -6.4658e-04, -1.0989e-04, -2.5722e-05, 1.7073e-06),
    12: (-4.0436, -9.0838e-03, 1.3464e-03, -1.1002e-04, 3.8049e-06),
    13: (-2.6916, 2.7511e-03, -7.5227e-05, 7.1937e-06, -4.7363e-07),
    14: (-8.5769, 9.3168e-03, -5.1578e-04, 1.4179e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-7")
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

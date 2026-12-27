"""US10466442B2/embodiment-2: telephoto lens, 4 elements, 3.2 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 550.0
STOP = 1
EPD = 3.2 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.015, None),  # 1: stop
    (INF, 0.18, (1.451, 67.8)),
    (INF, 0.015, None),
    (INF, 0.18, (1.508, 64.2)),
    (INF, 0.08, None),  # 5
    (1.099, 0.907, (1.508, 64.2)),
    (-2.508, 0.357, None),
    (-20.353, 0.25, (1.641, 19.5)),
    (0.742, 0.6, None),
    (1.425, 0.33, (1.641, 19.5)),  # 10
    (1.08, 0.374, None),
    (0.936, 0.4, (1.626, 21.5)),
    (27.778, 0.135, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.62196, 3.1623e-02, 3.0799e-02, 7.7548e-02, -1.3407e-01, 4.8283e-02),
    7: (-10.556, 4.2819e-01, -4.4288e-01, 5.5955e-02, -1.8201e-01, 2.5453e-01),
    8: (90.0, 2.3144e+00, -8.6225e+00, 2.4494e+01, -5.7401e+01, 5.1358e+01),
    9: (0.16668, 2.7379e+00, -6.7621e+00, 4.2572e+01, -2.2936e+02, 3.2092e+02),
    10: (0.06912, -1.0794e+00, 2.3106e+00, -6.0639e+00, 1.071e+01, -7.7529e+00),
    11: (-2.5504, -1.9899e+00, 3.7354e+00, -8.6617e+00, 1.243e+01, -7.4927e+00),
    12: (0.181, -3.3245e-01, -6.8095e-01, 4.0885e+00, -1.6529e+01, 1.7253e+01),
    13: (90.0, -2.7306e-02, 3.1734e+00, -1.2168e+01, 1.5218e+01, -5.0918e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-2")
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

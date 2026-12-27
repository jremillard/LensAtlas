"""US10197772B2/embodiment-2: camera lens, 5 elements, 6.3 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.3 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (-47.619, 1.2, (1.923, 20.9)),  # 1
    (-19.647, 2.491, None),
    (-2.89, 2.023, (1.65, 21.5)),
    (-9.478, 0.165, None),
    (13.652, 4.311, (1.804, 46.5)),  # 5
    (-5.907, -0.594, None),
    (INF, 4.157, None),  # 7: stop
    (-45.959, 1.826, (1.544, 55.9)),
    (-1.767, 0.299, None),
    (-1.507, 0.8, (1.65, 21.5)),  # 10
    (-4.784, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.104, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.8573, 4.058e-03, -1.873e-04, 0.0, 0.0),
    4: (5.5877, 8.5773e-03, 1.1328e-04, 0.0, 0.0),
    8: (-99.0, 1.7438e-03, -2.317e-04, -6.3537e-05, 6.6087e-06),
    9: (-6.1499, -9.6193e-03, 7.6908e-04, -9.525e-05, 1.0083e-05),
    10: (-6.9026, -1.3135e-02, 3.2825e-04, 1.7353e-04, -8.4039e-06),
    11: (-82.437, -8.9365e-03, 7.4608e-04, -1.0667e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-2")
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

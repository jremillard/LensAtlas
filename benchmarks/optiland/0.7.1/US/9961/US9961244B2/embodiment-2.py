"""US9961244B2/embodiment-2: camera lens, 7 elements, 7.8 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.8 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (500.0, 0.8, (1.648, 33.8)),  # 1
    (6.79, 2.17, None),
    (11.849, 2.07, (1.804, 46.5)),
    (INF, 1.29, None),
    (INF, -0.78, None),  # 5: stop
    (6.429, 2.35, (1.729, 54.7)),
    (-99.548, 2.77, None),
    (-6.97, 0.8, (1.785, 25.7)),
    (5.498, 3.1, (1.804, 46.5)),
    (-7.261, 0.1, None),  # 10
    (6.437, 0.8, (1.639, 23.5)),
    (4.207, 0.632, None),
    (2.992, 0.8, (1.639, 23.5)),
    (3.147, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),  # 15
    (INF, 0.853, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-14.374, -6.862e-04, -1.0764e-03, -5.5923e-06, 1.7851e-05, -4.1626e-06, 2.6656e-07),
    12: (0.4447, -1.9747e-02, 1.385e-03, -2.9421e-04, 2.4304e-05, -7.095e-07, 6.1546e-20),
    13: (-4.1253, -9.6817e-03, -1.4403e-03, 2.6698e-04, -1.0006e-05, 4.0083e-15, 4.6237e-17),
    14: (-0.24137, -2.3908e-02, 2.1377e-04, 1.2391e-04, -7.6044e-06, -2.12e-17, -2.6657e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9961244B2/embodiment-2")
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

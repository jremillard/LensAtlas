"""US11480757B2/embodiment-3: telephoto lens, 3 elements, 27.53 mm, f/3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 27.53 / 3.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.805, 1.259, (1.623, 25.7)),  # 1
    (22.902, 0.119, None),
    (11.177, 1.312, (1.642, 21.8)),
    (4.15, 1.157, None),
    (17.719, 1.283, (1.804, 46.6)),  # 5
    (-34.929, -0.189, None),
    (INF, 5.189, None),  # 7: stop
    (INF, 13.007, (1.676, 51.4)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.758, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.38718, -3.795e-04, -1.8712e-04, 2.7e-05, -1.8557e-06, 5.1445e-08, -4.3754e-10, 0.0),
    2: (0.0, -5.3294e-03, 7.5432e-04, -1.3298e-05, -4.3561e-06, 3.5966e-07, -1.1594e-08, 1.4445e-10),
    3: (0.0, -7.6402e-03, 1.3065e-03, -8.4048e-05, 7.3212e-07, 1.7727e-07, -8.8439e-09, 1.3832e-10),
    4: (0.0, -5.1541e-03, 5.1336e-04, -8.8447e-05, 9.8197e-06, -7.6982e-07, 3.5066e-08, -7.3391e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-3")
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

"""US11467376B2/embodiment-2: telephoto lens, 3 elements, 27.06 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 27.06 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.749, None),  # 1: stop
    (10.793, 2.886, (1.85, 32.3)),
    (INF, 0.345, None),
    (-43.535, 0.5, (1.669, 19.5)),
    (13.794, 1.554, None),  # 5
    (-6.66, 0.859, (1.544, 56)),
    (-5.809, -0.566, None),
    (INF, 5.566, None),
    (INF, 13.007, (1.729, 54.7)),
    (INF, 1.0, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 8.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.0, 6.5186e-05, -2.8624e-05, 1.4389e-05, -2.1419e-06, 1.2771e-07, -2.88e-09, 0.0),
    5: (0.0, -1.1384e-04, -6.3809e-05, 2.2786e-05, -2.5968e-06, 1.0293e-07, -1.2333e-09, 0.0),
    6: (0.0, -1.2073e-03, -5.7425e-05, 1.0022e-05, 3.543e-06, -7.2233e-07, 4.9945e-08, -1.1579e-09),
    7: (0.0, -4.4688e-04, -1.0446e-05, 3.1241e-06, 2.0311e-06, -3.4905e-07, 2.2514e-08, -4.7601e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467376B2/embodiment-2")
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

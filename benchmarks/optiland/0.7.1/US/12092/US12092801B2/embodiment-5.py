"""US12092801B2/embodiment-5: telephoto lens, 8 elements, 12.9 mm, f/3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 12.9 / 3.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (-73.4531, 1.2089, (1.618, 63.39)),  # 1
    (-13.5726, 0.03, None),
    (-27.1643, 0.354, (1.755, 27.58)),
    (14.5843, 0.8097, None),
    (8.6164, 0.6, (1.544, 56.11)),  # 5
    (7.8151, 0.8717, None),
    (11.2496, 0.7277, (1.671, 19.24)),
    (15.9112, 17.245, None),
    (9.3778, 0.8745, (1.618, 63.39)),
    (1464.2189, 0.03, None),  # 10
    (6.4609, 1.0, (1.658, 50.88)),
    (21.158, 0.3205, None),
    (53.0806, 1.9, (1.717, 29.62)),
    (4.5389, 0.4938, None),
    (INF, 0.5, None),  # 15: stop
    (14.0449, 1.0421, (1.544, 56.11)),
    (-82.9117, 11.03, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 1.8523, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -2.55e-03, 0.0),
    6: (0.0, -2.89e-03, 2e-05),
    7: (0.0, -2.7e-04, 3e-05),
    8: (0.0, -1.3e-04, 2e-05),
    16: (0.0, -2.4e-04, 0.0),
    17: (0.0, -1.9e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12092801B2/embodiment-5")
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

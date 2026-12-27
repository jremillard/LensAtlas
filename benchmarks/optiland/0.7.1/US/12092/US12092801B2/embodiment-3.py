"""US12092801B2/embodiment-3: telephoto lens, 8 elements, 20 mm, f/4.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 20 / 4.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.9418, 1.0839, (1.618, 63.39)),  # 1
    (-412.2696, 0.1537, None),
    (-53.9572, 0.354, (1.755, 27.58)),
    (15.6453, 0.2535, None),
    (12.5951, 0.6, (1.544, 56.11)),  # 5
    (5.6097, 0.4644, None),
    (8.6946, 0.9264, (1.671, 19.24)),
    (16.9475, 6.3794, None),
    (13.6415, 0.9379, (1.618, 63.39)),
    (-30.4589, 0.03, None),  # 10
    (6.188, 1.0, (1.658, 50.88)),
    (15.9444, 0.1665, None),
    (29.2763, 1.9, (1.717, 29.62)),
    (4.8078, 0.5743, None),
    (INF, 0.5, None),  # 15: stop
    (11.8479, 0.6965, (1.544, 56.11)),
    (42.1727, 15.5277, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.7468, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -2.54e-03, 7e-05),
    6: (0.0, -2.71e-03, 4e-05),
    7: (0.0, -1e-05, 0.0),
    8: (0.0, -3.6e-04, 3e-05),
    16: (0.0, 9e-05, -2e-05),
    17: (0.0, 1.6e-04, -2e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12092801B2/embodiment-3")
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

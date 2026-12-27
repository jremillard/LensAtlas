"""US12092801B2/embodiment-1: telephoto lens, 8 elements, 12.9 mm, f/3.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 12.9 / 3.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.2905, 1.2835, (1.618, 63.39)),  # 1
    (-68.5775, 2.337, None),
    (-27.3535, 0.354, (1.755, 27.58)),
    (13.6942, 0.2523, None),
    (8.6676, 0.9606, (1.544, 56.11)),  # 5
    (5.1209, 1.5042, None),
    (12.2059, 0.8998, (1.671, 19.24)),
    (77.404, 14.7505, None),
    (8.7959, 1.0, (1.618, 63.39)),
    (-32.2079, 0.03, None),  # 10
    (7.6365, 1.0, (1.658, 50.88)),
    (30.3382, 0.3657, None),
    (-61.8517, 1.9, (1.717, 29.62)),
    (4.9794, 0.3981, None),
    (INF, 0.5, None),  # 15: stop
    (11.5589, 0.9633, (1.544, 56.11)),
    (123.3922, 11.5277, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.8634, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -2.23e-03, 2e-05),
    6: (0.0, -3.07e-03, 1e-05),
    7: (0.0, -1.1e-04, 2e-05),
    8: (0.0, -2e-04, 2e-05),
    16: (0.0, -2.5e-04, -1e-05),
    17: (0.0, -1.6e-04, -2e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12092801B2/embodiment-1")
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

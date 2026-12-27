"""US10048466B2/embodiment-6: wide-angle lens, 6 elements, 2.54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.54 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.529, 1.735, (1.729, 54.5)),  # 1
    (3.075, 2.869, None),
    (-7.179, 2.4, (1.634, 23.8)),
    (-16.024, 0.831, None),
    (6.17, 3.213, (1.847, 23.8)),  # 5
    (4.426, 0.125, None),
    (INF, 0.1, None),  # 7: stop
    (6.005, 2.868, (1.754, 52.3)),
    (-6.25, 0.1, None),
    (6.582, 3.198, (1.62, 60.3)),  # 10
    (-4.037, 0.08, None),
    (-3.776, 0.42, (1.66, 20.4)),
    (192.059, 0.758, None),
    (INF, 0.85, (1.517, 64.2)),
    (INF, 2.002, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-6.3753, 6.7133e-04, 8.337e-05, -2.3139e-06),
    4: (-2.803, 3.1591e-03, 9.56e-05, -3.2671e-06),
    12: (0.63102, 3.2602e-03, 2.4882e-04, 0.0),
    13: (20.0, 2.2761e-03, 2.6539e-04, -6.9401e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-6")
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

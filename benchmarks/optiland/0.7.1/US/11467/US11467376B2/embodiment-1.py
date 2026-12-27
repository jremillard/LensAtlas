"""US11467376B2/embodiment-1: telephoto lens, 3 elements, 29.02 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 29.02 / 3.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.223, 2.656, (1.853, 39)),  # 1
    (-99.144, 0.052, None),
    (INF, 0.7, (1.785, 26.1)),
    (7.703, 1.594, None),
    (-7.552, 0.8, (1.544, 56)),  # 5
    (-7.019, -0.731, None),
    (INF, 5.731, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 8.821, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.551e-05, 7.1576e-06, -2.455e-07, -9.365e-09, 0.0, 0.0, 0.0),
    2: (0.0, -1.378e-04, 4.8443e-05, -4.3983e-06, 1.0842e-07, 0.0, 0.0, 0.0),
    5: (0.0, -1.4503e-03, 2.9848e-04, -2.5255e-05, -2.9913e-07, 2.0226e-07, -1.1263e-08, 2.364e-10),
    6: (0.0, -7.2452e-04, 1.8693e-04, -1.0972e-05, -1.0198e-06, 2.2631e-07, -1.3224e-08, 3.0033e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467376B2/embodiment-1")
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

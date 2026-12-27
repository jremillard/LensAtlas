"""US10073247B2/table-12: wide-angle lens, 6 elements, 1.94 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.94 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.106, 1.0, (1.816, 23.8)),  # 1
    (3.119, 3.34, None),
    (3.484, 0.65, (1.616, 23.5)),
    (2.904, 1.19, None),
    (INF, 2.2, (1.816, 23.8)),  # 5
    (-3.729, -0.39, None),
    (INF, 0.49, None),  # 7: stop
    (6.784, 3.24, (1.737, 26.5)),
    (-3.288, 0.01, (1.501, 38.8)),
    (-3.286, 0.6, (1.816, 23.8)),  # 10
    (-23.297, 1.0, None),
    (INF, 0.4, (1.508, 64.2)),
    (INF, 1.265, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.14115, -3.684e-03, -6.9874e-03, 7.6294e-04, -1.4676e-04),
    4: (0.38986, 4.5706e-03, -7.6085e-03, 3.1703e-04, 3.4198e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073247B2/table-12")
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

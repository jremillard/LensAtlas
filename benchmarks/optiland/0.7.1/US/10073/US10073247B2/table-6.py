"""US10073247B2/table-6: wide-angle lens, 5 elements, 2.28 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.28 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (-26.473, 1.0, (1.508, 64.1)),  # 1
    (2.483, 1.191, None),
    (4.354, 0.925, (1.616, 23.5)),
    (3.169, 0.62, None),
    (-17.827, 1.812, (1.616, 23.5)),  # 5
    (-2.174, -0.528, None),
    (INF, 0.628, None),  # 7: stop
    (10.229, 2.716, (1.816, 23.8)),
    (-3.438, 0.055, None),
    (-3.274, 1.078, (1.559, 56.4)),  # 10
    (-76.241, 1.0, None),
    (INF, 0.4, (1.508, 64.2)),
    (INF, 1.097, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.61928, -9.6099e-03, -2.2161e-03, 6.3765e-04, -1.1988e-04, -1.1401e-14),
    4: (4.5448, -1.5886e-02, -4.5856e-03, 1.0682e-03, -7.2912e-04, 0.0),
    5: (-1.0, -2.3955e-02, -1.9071e-03, -2.5136e-03, 1.5687e-04, -1.1465e-14),
    6: (0.12057, 6.598e-04, -9.3239e-04, 4.3725e-04, -1.6067e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073247B2/table-6")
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

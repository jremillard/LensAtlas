"""US10073247B2/table-1: wide-angle lens, 5 elements, 1.77 mm, f/1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.77 / 1.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.107, 1.25, (1.963, 20.7)),  # 1
    (2.586, 3.355, None),
    (10.257, 1.106, (1.967, 21)),
    (59.907, 0.677, None),
    (-12.317, 1.968, (1.635, 20.4)),  # 5
    (-3.429, -0.334, None),
    (INF, 0.434, None),  # 7: stop
    (15.761, 1.596, (1.967, 21)),
    (-7.008, 1.537, (1.509, 64.2)),
    (-13.75, 1.0, None),  # 10
    (INF, 0.4, (1.509, 64.2)),
    (INF, 1.807, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.4471, -1.865e-05, -1.2861e-05, -1.3085e-08, 1.3872e-08),
    2: (0.05005, 1.3186e-03, -2.5137e-04, 1.0084e-04, -1.4007e-05),
    5: (30.167, -9.3073e-03, -1.971e-04, -1.1894e-04, -7.4947e-07),
    6: (-0.38383, -1.8649e-03, -3.2601e-04, 2.0147e-05, -5.9894e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073247B2/table-1")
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

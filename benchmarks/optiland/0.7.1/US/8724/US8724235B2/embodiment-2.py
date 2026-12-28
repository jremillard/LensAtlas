"""US8724235B2/embodiment-2: miniature camera lens, 3 elements, 1.69 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.69 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.69889, 0.436, (1.544, 55.9)),  # 1
    (-1.22041, -0.048, None),
    (INF, 0.36, None),  # 3: stop
    (-0.34473, 0.287, (1.632, 23.4)),
    (-0.45792, 0.035, None),  # 5
    (1.59676, 0.44, (1.544, 55.9)),
    (1.35875, 0.25, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-22.8108, 1.81729e-01, -5.75066e+00, 2.27095e+01, -7.76092e+01, 0.0),
    2: (0.0, -9.06e-01, 2.38381e+00, -2.78202e+01, 1.03098e+02, 0.0),
    4: (-2.19809, -2.92888e+00, 3.20397e+01, -1.014e+02, 1.17552e+02, 0.0),
    5: (-1.82183, -1.63112e-02, 5.2204e+00, -3.38412e-01, -1.2955e+01, 0.0),
    6: (-9.92196, 2.37878e-02, -2.4351e-02, -1.51644e-02, 0.0, 0.0),
    7: (-29.4521, -3.16388e-01, 6.5853e-01, -8.15018e-01, 4.73235e-01, -1.18004e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724235B2/embodiment-2")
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

"""US8934180B2/embodiment-8: miniature camera lens, 5 elements, 1.96 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.96 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.065, None),  # 1: stop
    (1.28, 0.391, (1.544, 55.9)),
    (109.234, 0.159, None),
    (-3.668, 0.361, (1.544, 55.9)),
    (-1.328, 0.113, None),  # 5
    (-0.73, 0.275, (1.65, 21.4)),
    (-1.73, 0.03, None),
    (-1.628, 0.258, (1.544, 55.9)),
    (-1.159, 0.031, None),
    (0.74, 0.512, (1.544, 55.9)),  # 10
    (0.654, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.2225, 2.1229e-01, -1.0049e+00, 3.822e+00, -1.1053e+01, 1.1219e+00, -5.0358e+00, 0.0),
    3: (-50.0, -3.0267e-01, -1.3758e+00, 2.0741e+00, -4.4681e+00, -9.823e+00, 1.0333e+01, 0.0),
    4: (-3.4871, -5.5526e-01, -2.7841e-02, -1.1983e+01, 5.0684e+01, -1.1589e+02, 1.086e+02, 0.0),
    5: (-23.403, -1.3468e+00, 4.1771e-01, -5.1512e-01, 4.4218e+00, -4.7699e-01, -8.3713e+00, 0.0),
    6: (-1.4485, -1.3041e+00, 2.5468e+00, -1.7437e+00, 9.5904e+00, -2.3958e+01, 1.739e+01, 0.0),
    7: (-1.9992, -8.8793e-01, 1.5081e+00, -3.4818e-01, -7.2301e-01, 7.8797e-01, 2.2959e-01, 0.0),
    8: (-50.0, 1.5418e+00, -5.6594e+00, 1.2899e+01, -2.0484e+01, 1.8392e+01, -6.8817e+00, 0.0),
    9: (-1.2775, 1.6123e+00, -2.2215e+00, 8.8692e-01, 6.0771e-01, -7.4506e-01, 2.832e-01, -5.5024e-02),
    10: (-1.9501, -9.2205e-01, 1.4519e+00, -1.5479e+00, 1.0319e+00, -4.0192e-01, 8.2972e-02, -7.6822e-03),
    11: (-3.3724, -3.4427e-01, 4.3174e-01, -3.9114e-01, 2.1712e-01, -7.0872e-02, 1.2306e-02, -8.8804e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934180B2/embodiment-8")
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

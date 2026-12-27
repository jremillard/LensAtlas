"""US8878975B2/embodiment-6: miniature camera lens, 4 elements, 3.66 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.66 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.24711, 0.559, (1.544, 55.9)),  # 1
    (-20.1207, 0.013, None),
    (INF, 0.035, None),  # 3: stop
    (-4.3637, 0.251, (1.64, 23.3)),
    (9.282, 0.763, None),  # 5
    (-2.37015, 0.949, (1.544, 55.9)),
    (-1.04094, 0.33, None),
    (-9.5992, 0.29, (1.544, 55.9)),
    (1.30901, 0.4, None),
    (INF, 0.25, (1.517, 64.2)),  # 10
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.476142, 1.7839e-02, -3.75378e-02, 9.41436e-02, -2.3412e-01, 0.0, 0.0, 0.0),
    2: (-39.2342, -3.41034e-02, 2.01865e-02, -1.1983e-01, 4.01208e-02, 0.0, 0.0, 0.0),
    4: (-42.3807, 1.5346e-01, -9.75772e-03, -5.86636e-02, 1.8027e-01, 4.56526e-02, 0.0, 0.0),
    5: (139.461, 3.05461e-01, -1.69222e-01, 2.80911e-01, 0.0, 0.0, 0.0, 0.0),
    6: (5.28307, -1.87796e-02, -2.41546e-02, -2.51894e-02, -1.49934e-01, 2.94982e-01, -1.2122e-02, -2.54436e-01),
    7: (-4.37741, -1.3164e-01, 7.51375e-02, -3.52012e-02, -7.78782e-03, 8.45028e-03, 1.64519e-03, -1.82607e-03),
    8: (16.5131, -7.13285e-02, 2.71388e-02, -1.19078e-03, -3.52735e-04, -8.1584e-05, 2.54454e-05, -1.22422e-06),
    9: (-8.93556, -6.92405e-02, 2.5161e-02, -6.78298e-03, 9.68004e-04, -1.62474e-05, -1.15174e-05, 8.50443e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-6")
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

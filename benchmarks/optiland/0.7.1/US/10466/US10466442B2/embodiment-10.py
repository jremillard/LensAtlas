"""US10466442B2/embodiment-10: telephoto lens, 4 elements, 3.4 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 756.0
STOP = 1
EPD = 3.4 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.019, None),  # 1: stop
    (INF, 0.328, (1.451, 67.8)),
    (INF, 0.019, None),
    (INF, 0.416, (1.508, 64.2)),
    (INF, 0.101, None),  # 5
    (1.891, 0.756, (1.966, 25.5)),
    (4.85, 0.063, None),
    (0.842, 0.41, (1.634, 20.4)),
    (0.572, 0.747, None),
    (-1.896, 0.265, (1.634, 20.4)),  # 10
    (-2.272, 0.278, None),
    (-1.704, 0.631, (1.535, 56)),
    (-0.886, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.76922, 8.9115e-02, 1.0811e-01, -1.9393e-01, 1.4034e-01, 0.0),
    9: (-0.97888, 4.1375e-01, 3.9869e-01, -4.1744e-01, -2.8902e+00, 0.0),
    10: (0.36951, 1.2575e-01, -9.1451e-01, 5.8024e+00, -3.4377e+01, 0.0),
    11: (4.4648, 8.2668e-01, -3.9448e-01, 1.1866e+01, -3.8721e+01, 2.8948e+01),
    12: (1.2831, 4.7084e-01, -4.2016e-01, 5.5071e+00, -1.1334e+01, 7.0299e+00),
    13: (0.0062063, 4.956e-02, 8.7141e-02, -4.108e-02, 3.7008e-01, 8.4198e-01),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

"""US10031317B2/embodiment-4: miniature camera lens, 3 elements, 3.67 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.144, 0.476, (1.544, 55.9)),
    (-5.629, 0.08, None),
    (-10.909, 0.891, (1.639, 23.5)),
    (1.53, 0.73, None),  # 5
    (-8.722, 0.694, (1.639, 23.5)),
    (-19.481, 0.0, None),
    (INF, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.445, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.0377, 3.3692e-02, 3.1509e-01, -9.946e-01, 1.7197e+00, -9.879e-01, 0.0),
    3: (-53.155, 1.0478e-01, 3.8199e-02, -1.9832e-01, 8.2316e-01, -1.0114e+00, 0.0),
    4: (90.0, 1.3918e-01, 9.623e-02, -4.1739e-01, 8.2958e-01, -1.0153e+00, 0.0),
    5: (-74.101, 2.5404e+00, -2.147e+01, 1.4803e+02, -5.9528e+02, 1.2666e+03, -1.0836e+03),
    6: (9.3183, 9.6762e-03, -1.0889e+00, 3.8971e+00, -7.6961e+00, 8.4045e+00, -3.6295e+00),
    7: (65.346, 4.6102e-02, -6.7214e-01, 1.4048e+00, -1.6242e+00, 9.6282e-01, -2.2096e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031317B2/embodiment-4")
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

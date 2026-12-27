"""US8988796B1/embodiment-8: wide-angle lens, 4 elements, 1.68 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.68 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.787, 0.278, (1.544, 55.9)),  # 1
    (12.133, 0.022, None),
    (INF, 0.145, None),  # 3: stop
    (-3.839, 0.668, (1.544, 55.9)),
    (-0.668, 0.194, None),  # 5
    (-0.273, 0.23, (1.639, 23.5)),
    (-0.569, 0.03, None),
    (0.784, 0.496, (1.53, 55.8)),
    (5.992, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3232, 1.6281e-02, 1.5823e-01, 5.9941e-01, -1.3812e+01, 4.5317e+01, -4.446e+01, -4.7734e+01),
    2: (53.151, -1.2122e-02, -1.194e+00, 1.2093e+01, -2.0003e+01, -1.4998e+03, 1.2389e+04, -2.9058e+04),
    4: (51.693, -2.5602e-01, -1.0332e+00, 1.0464e+01, -1.994e+02, 1.213e+03, -4.4615e+03, 6.2425e+03),
    5: (-0.59308, -1.1508e-01, -6.8787e-01, -9.7964e-02, -6.2734e+00, 2.8529e+01, -4.4589e+01, 2.7908e+01),
    6: (-1.0578, 4.0391e+00, -2.6571e+01, 1.2417e+02, -3.9394e+02, 8.2748e+02, -9.7331e+02, 4.7213e+02),
    7: (-3.0032, 9.4553e-02, -4.417e+00, 1.9085e+01, -4.1568e+01, 5.5376e+01, -4.1902e+01, 1.3653e+01),
    8: (-0.86121, -6.6716e-01, 1.1395e+00, -1.7698e+00, 1.6239e+00, -8.6944e-01, 2.5418e-01, -3.1838e-02),
    9: (5.661, 7.7788e-01, -1.2944e+00, 1.0967e+00, -5.7605e-01, 1.8609e-01, -3.3617e-02, 2.5144e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8988796B1/embodiment-8")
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

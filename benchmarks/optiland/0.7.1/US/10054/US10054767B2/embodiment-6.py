"""US10054767B2/embodiment-6: miniature camera lens, 6 elements, 4.713 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.713 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.909739014, 0.694, (1.544, 55.96)),
    (75.86990514, 0.0, None),
    (INF, 0.075, None),
    (6.131804368, 0.325, (1.584, 29.88)),  # 5
    (3.368669815, 0.373, None),
    (3.626294858, 0.325, (1.642, 22.46)),
    (2.238777773, 0.134, None),
    (2.873247165, 0.85, (1.544, 55.96)),
    (-9.699818102, 0.493, None),  # 10
    (-1.711275285, 0.977, (1.544, 55.96)),
    (-1.291070246, 0.05, None),
    (2.789177322, 0.925, (1.642, 22.46)),
    (1.400897429, 0.729, None),
    (INF, 0.269, (1.517, 64.13)),  # 15
    (INF, 1.081, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-77.69994, 1.337743e-01, -2.19268e-01, 2.51729e-01, -1.98639e-01, 9.693028e-02, -2.635284e-02, 3.016905e-03),
    3: (-22.94206, 3.723703e-02, -1.965532e-01, 2.363838e-01, -1.573076e-01, 6.135687e-02, -1.345582e-02, 1.283905e-03),
    5: (-90.0, 1.392474e-01, -3.333182e-01, 3.436517e-01, -1.929823e-01, 6.096643e-02, -1.013267e-02, 6.661149e-04),
    6: (-52.5399, 2.082464e-01, -3.320451e-01, 3.06115e-01, -1.733317e-01, 5.918826e-02, -1.14577e-02, 9.56813e-04),
    7: (1.945177, -6.827014e-02, 5.908127e-02, -8.965738e-02, 6.926778e-02, -2.938715e-02, 6.165369e-03, -4.885752e-04),
    8: (-1.566477, -1.195002e-01, 1.176086e-01, -1.1416e-01, 6.946864e-02, -2.467856e-02, 4.596713e-03, -3.404033e-04),
    9: (-3.945608, -4.405342e-02, 4.943602e-02, -3.695327e-02, 1.601537e-02, -3.767724e-03, 3.670239e-04, -4.046246e-06),
    10: (9.466769, -2.842747e-03, 1.098178e-02, -7.367216e-03, 1.42321e-03, 4.192753e-04, -2.075023e-04, 2.224316e-05),
    11: (-1.999109, 1.167439e-02, 2.687348e-03, -1.096093e-02, 9.060729e-03, -2.7793e-03, 3.767371e-04, -1.9272e-05),
    12: (-4.43801, -1e-01, 7.673034e-02, -4.286239e-02, 1.54001e-02, -3.024889e-03, 2.992338e-04, -1.181199e-05),
    13: (-0.6925868, -3.778601e-02, 3.941447e-03, -7.947524e-04, 1.97319e-04, -3.647095e-05, 3.659907e-06, -1.464784e-07),
    14: (-5.3471, -2.638376e-03, -2.923733e-03, 8.435767e-04, -1.301442e-04, 1.127261e-05, -5.1123e-07, 9.536448e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10054767B2/embodiment-6")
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

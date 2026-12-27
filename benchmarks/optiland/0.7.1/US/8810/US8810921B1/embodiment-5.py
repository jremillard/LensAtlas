"""US8810921B1/embodiment-5: miniature camera lens, 5 elements, 3.48 mm, f/2.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.48 / 2.36

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.822, 0.343, (1.514, 56.8)),
    (1.818, 0.072, None),
    (1.873, 0.401, (1.486, 85.2)),
    (-102.237, 0.421, None),  # 5
    (-3.29, 0.323, (1.633, 23.4)),
    (80.098, 0.196, None),
    (-10.992, 0.846, (1.544, 55.9)),
    (-1.129, 0.397, None),
    (1.732, 0.35, (1.514, 56.8)),  # 10
    (0.745, 0.8, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.427, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.0622, 9.6757e-02, 2.891e-02, -6.0389e-01, 1.5325e+00, -2.1041e+00, 1.5344e+00, -5.5299e-01),
    3: (-7.8551, -6.038e-02, -1.9424e-01, 3.1024e-01, -9.1973e-01, 8.9022e-01, -2.99e-01, -1.0451e-01),
    4: (-4.7156, -1.2439e-01, -1.3884e-01, 1.1242e-01, -8.1382e-01, 7.5425e-01, -3.4386e-01, 2.142e-01),
    5: (50.0, -1.1557e-01, -1.3933e-01, 9.8773e-02, -4.4307e-01, 5.6433e-01, -2.1527e-01, 6.2571e-02),
    6: (4.4119, -2.4338e-01, -1.6453e-01, 3.581e-01, -6.1334e-01, 1.131e+00, -8.2482e-01, 2.0267e-01),
    7: (-1.0, -2.1353e-01, 2.0616e-01, -5.2517e-01, 7.3211e-01, -4.4861e-01, 1.1022e-01, -4.3787e-04),
    8: (32.644, -7.0398e-02, 3.8301e-01, -9.1927e-01, 1.0403e+00, -6.3041e-01, 1.9105e-01, -2.1302e-02),
    9: (-2.3159, -4.8988e-02, 9.6577e-02, -7.5536e-02, 1.0777e-02, 1.6809e-02, -8.8465e-03, 1.3604e-03),
    10: (-20.0, -1.3904e-01, 4.9289e-02, -1.595e-02, 4.834e-03, -8.7335e-04, 6.4566e-05, -5.7839e-07),
    11: (-3.6647, -1.1781e-01, 5.3874e-02, -1.8541e-02, 4.1562e-03, -5.8134e-04, 4.5959e-05, -1.5589e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8810921B1/embodiment-5")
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

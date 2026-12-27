"""US10007093B2/embodiment-5: miniature camera lens, 6 elements, 4.11 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.11 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.261, None),  # 1: stop
    (1.813, 0.5, (1.544, 55.9)),
    (3.437, 0.223, None),
    (5.534, 0.5, (1.66, 20.4)),
    (2.555, 0.05, None),  # 5
    (3.187, 0.943, (1.544, 55.9)),
    (-7.423, 0.231, None),
    (-4.907, 0.35, (1.544, 55.9)),
    (-1.687, 0.069, None),
    (-4.044, 0.4, (1.66, 20.4)),  # 10
    (-5.211, 0.684, None),
    (-2.143, 0.5, (1.515, 56.5)),
    (3.752, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.191, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.93991, 1.2044e-02, 3.1652e-02, -2.5808e-02, 1.7281e-02),
    3: (1.0, -5.654e-02, 7.951e-02, -1.0596e-01, 6.151e-02),
    4: (-1.0, -1.187e-01, 8.3021e-02, -1.0404e-01, 4.9159e-02),
    5: (-13.358, -4.8862e-02, 8.0258e-02, -6.2083e-02, 2.1604e-02),
    6: (-22.47, -1.8348e-02, 6.1627e-02, -4.688e-02, 1.301e-02),
    7: (-47.831, -5.5981e-02, -1.5302e-02, -6.8982e-03, 4.1983e-03),
    8: (10.795, -2.1733e-02, 2.8317e-02, -4.4345e-02, 1.4169e-02),
    9: (-8.0843, -3.6955e-02, 1.2012e-02, 7.8435e-04, -8.041e-04),
    10: (-50.0, 3.7999e-02, -1.0694e-01, 4.8624e-02, -8.8174e-03),
    11: (-1.0, 5.2562e-02, -6.8645e-02, 2.2258e-02, -2.4626e-03),
    12: (-1.3674, 7.7208e-03, -4.0921e-02, 1.2229e-02, -1.1067e-03),
    13: (-1.0002, -4.6542e-02, 7.1018e-03, -6.5051e-04, 1.8677e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007093B2/embodiment-5")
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

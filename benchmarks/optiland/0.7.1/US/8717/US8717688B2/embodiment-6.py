"""US8717688B2/embodiment-6: miniature camera lens, 5 elements, 3 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.121, None),  # 1: stop
    (1.409, 0.482, (1.544, 55.9)),
    (-263.399, 0.221, None),
    (-1.481, 0.236, (1.64, 23.3)),
    (-4.847, 0.141, None),  # 5
    (1.926, 0.297, (1.544, 55.9)),
    (15.684, 0.396, None),
    (-1.055, 0.436, (1.544, 55.9)),
    (-0.831, 0.151, None),
    (1.959, 0.445, (1.535, 56.3)),  # 10
    (0.839, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.462, 1.6844e-02, 1.7832e-01, -1.2742e+00, 2.9936e+00, -4.0863e+00, 1.3267e+00),
    3: (-1.0, -1.285e-01, -2.5703e-01, 2.9556e-01, -1.4846e+00, 2.204e+00, -1.1185e+00),
    4: (-2.4474, 6.6204e-02, 6.1558e-02, -7.4883e-01, 9.7447e-01, 7.3476e-01, -7.7139e-01),
    5: (8.583, -4.2342e-03, 5.5108e-01, -8.6756e-01, -1.2205e-01, 1.7537e+00, -1.2358e+00),
    6: (-11.251, -2.0944e-01, 4.2152e-01, -1.6882e+00, 4.1742e+00, -7.1344e+00, 4.1876e+00),
    7: (20.0, -1.0855e-01, -3.5966e-01, 1.2023e+00, -1.8871e+00, 9.6586e-01, 6.0564e-02),
    8: (-1.3446, 8.4253e-03, -4.0975e-01, 5.1366e-01, 9.5254e-01, -1.4895e+00, 5.1087e-01),
    9: (-3.3353, -3.5031e-01, 5.5438e-01, -9.6633e-01, 1.3925e+00, -9.0395e-01, 2.0348e-01),
    10: (-26.536, -1.6213e-01, 4.6923e-04, 9.088e-02, -8.8936e-02, 3.4924e-02, -4.7105e-03),
    11: (-5.1327, -1.7633e-01, 1.3103e-01, -8.2955e-02, 3.2142e-02, -7.1546e-03, 6.9266e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-6")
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

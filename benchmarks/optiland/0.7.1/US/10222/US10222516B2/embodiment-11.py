"""US10222516B2/embodiment-11: miniature camera lens, 6 elements, 4.06 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.06 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.367, None),  # 1: stop
    (1.592, 0.605, (1.544, 55.9)),
    (8.629, 0.059, None),
    (10.098, 0.23, (1.639, 23.5)),
    (3.377, 0.336, None),  # 5
    (8.537, 0.265, (1.544, 55.9)),
    (11.446, 0.19, None),
    (6.931, 0.33, (1.639, 23.5)),
    (4.032, 0.266, None),
    (-25.689, 0.841, (1.544, 55.9)),  # 10
    (-1.115, 0.312, None),
    (-4.059, 0.4, (1.535, 55.7)),
    (1.49, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.662061, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1795, 2.1298e-02, 7.7177e-02, -1.6295e-01, 1.7349e-01, -9.0071e-02, 7.6662e-03, 0.0),
    3: (-89.989, -6.9842e-02, 5.3215e-02, 1.7503e-02, -8.7151e-02, 5.4939e-02, -1.5081e-02, 0.0),
    4: (-75.442, -1.0219e-01, 2.115e-01, -1.5382e-01, 5.7102e-02, 2.1322e-02, -1.4843e-02, 0.0),
    5: (-4.1022, -1.1451e-02, 1.1799e-01, 1.3266e-02, -1.8583e-01, 2.7648e-01, -1.0075e-01, 0.0),
    6: (-47.206, -3.0841e-02, -2.4006e-01, 5.5023e-01, -9.1365e-01, 7.5321e-01, -2.0675e-01, 0.0),
    7: (-90.0, -9.2301e-02, -2.2449e-02, 9.841e-02, -3.5363e-01, 4.4435e-01, -2.0262e-01, 3.0196e-02),
    8: (-1.0, -2.7717e-01, 3.8715e-01, -5.5802e-01, 4.8133e-01, -1.8717e-01, 1.9752e-02, 1.8695e-03),
    9: (-27.947, -2.3007e-01, 3.2435e-01, -4.2197e-01, 3.5584e-01, -1.6503e-01, 3.8612e-02, -3.6026e-03),
    10: (-9.7365, -1.1707e-01, 9.0921e-02, -1.1243e-01, 8.0011e-02, -2.6434e-02, 4.0061e-03, -2.2716e-04),
    11: (-3.9399, -9.4597e-02, 6.2733e-02, -5.003e-02, 2.6594e-02, -6.2988e-03, 6.0335e-04, -1.6218e-05),
    12: (-36.213, -9.5534e-02, 2.8327e-02, -3.5414e-03, 5.2867e-04, -1.1796e-04, 1.4254e-05, -6.2513e-07),
    13: (-8.7875, -6.2164e-02, 2.2504e-02, -6.6427e-03, 1.2779e-03, -1.4986e-04, 9.5108e-06, -2.4454e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222516B2/embodiment-11")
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

"""US9411134B1/embodiment-6: miniature camera lens, 5 elements, 2.86 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.098, None),  # 1: stop
    (1.21, 0.24, (1.639, 23.5)),
    (1.044, 0.121, None),
    (3.369, 0.463, (1.544, 55.9)),
    (-1.054, 0.03, None),  # 5
    (-3.27, 0.3, (1.639, 23.5)),
    (-84.864, 0.4, None),
    (-1.081, 0.4, (1.639, 23.5)),
    (-3.065, 0.206, None),
    (0.952, 0.7, (1.53, 55.8)),  # 10
    (1.339, 0.6, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2026, -2.2329e-02, -3.4163e-01, -2.4386e-01, 7.4018e-01, -2.3789e+00, 0.0, 0.0),
    3: (-8.2496, 5.0339e-01, -2.2293e+00, 3.9628e+00, -5.2053e+00, -2.9064e-02, 0.0, 0.0),
    4: (-7.043, -1.0545e-01, -8.8656e-03, 6.4169e-01, -1.6611e+00, 4.8181e-01, -8.9488e-01, 0.0),
    5: (-3.9628, 2.5331e-01, -3.4842e+00, 1.3823e+01, -2.3982e+01, -5.4091e+00, 6.8137e+01, -5.6136e+01),
    6: (-1.0, 2.5626e-01, -2.9479e+00, 9.9041e+00, -2.0335e+01, 1.5644e+01, 0.0, 0.0),
    7: (-7.0093, -3.8942e-01, 3.0876e-02, -5.1237e-01, 1.5851e+00, -1.3176e+00, 3.6437e-01, 1.0927e-01),
    8: (-3.0316, -1.6878e-01, -5.2483e-01, 2.0446e+00, 1.5448e-01, -4.4204e+00, 4.328e+00, -1.3248e+00),
    9: (-1.0001, -5.455e-01, 1.3281e+00, -2.2652e+00, 3.6862e+00, -3.5712e+00, 1.7013e+00, -3.1427e-01),
    10: (-7.2672, -4.1305e-03, -3.5351e-01, 5.3205e-01, -3.8381e-01, 1.3813e-01, -1.8889e-02, -5.8314e-04),
    11: (-1.1065, -1.5373e-01, -8.1162e-02, 1.5556e-01, -1.0249e-01, 3.5187e-02, -6.263e-03, 4.5475e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411134B1/embodiment-6")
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

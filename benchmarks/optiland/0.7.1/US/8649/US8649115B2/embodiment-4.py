"""US8649115B2/embodiment-4: miniature camera lens, 5 elements, 2.97 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.97 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.166, 0.344, (1.53, 55.8)),  # 1
    (-2.583, -0.085, None),
    (INF, 0.409, None),  # 3: stop
    (-3.747, 0.351, (1.614, 25.6)),
    (-2.943, 0.264, None),  # 5
    (-1.296, 0.24, (1.65, 21.4)),
    (-3.277, 0.083, None),
    (-2.683, 0.71, (1.53, 55.8)),
    (-0.792, 0.099, None),
    (1.503, 0.46, (1.53, 55.8)),  # 10
    (0.68, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.516, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1109, -1.7147e-01, -1.9902e-01, 1.5582e-02, -5.2896e-01, 3.3213e-02, -7.8807e-02),
    2: (-16.801, -2.7682e-01, -1.6967e-01, 3.0343e-01, -4.0272e-01, -2.9449e-01, 1.4814e-01),
    4: (-50.0, -7.5084e-02, -1.6601e-01, 5.3524e-01, -1.1763e+00, 1.2852e+00, -3.2517e-01),
    5: (-14.462, 8.5187e-03, -3.8984e-01, 3.9267e-01, -4.9471e-01, 2.195e-01, 1.7399e-01),
    6: (-3.7187, -1.4089e-01, -1.0592e-01, -9.6012e-02, 4.9354e-01, -2.5228e-01, 0.0),
    7: (-1.0, 3.6331e-02, -8.6213e-02, 1.4093e-01, -4.3956e-02, -5.5455e-03, 0.0),
    8: (3.2663, 1.0412e-01, 1.1168e-01, -2.4653e-01, 2.6697e-01, -1.3517e-01, 2.9263e-02),
    9: (-3.2874, -2.0656e-01, 2.4135e-01, -1.5405e-01, 6.4141e-02, 1.1474e-03, -4.5556e-03),
    10: (-5.2224, -5.3756e-02, 1.0123e-02, -6.887e-04, -4.2269e-05, -2.6519e-05, 6.3502e-06),
    11: (-3.683, -6.4491e-02, 2.4932e-02, -8.2017e-03, 1.742e-03, -2.2094e-04, 1.2115e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649115B2/embodiment-4")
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

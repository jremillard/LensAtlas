"""US10073249B2/embodiment-2: miniature camera lens, 6 elements, 1.97 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.97 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.649, 0.254, (1.544, 55.9)),  # 1
    (19.545, 0.113, None),
    (INF, -0.075, None),  # 3: stop
    (1.242, 0.258, (1.544, 55.9)),
    (1.469, 0.094, None),  # 5
    (1.066, 0.18, (1.64, 23.3)),
    (1.044, 0.167, None),
    (8.351, 0.483, (1.544, 55.9)),
    (-0.689, 0.07, None),
    (-0.464, 0.281, (1.64, 23.3)),  # 10
    (-0.566, 0.035, None),
    (1.109, 0.313, (1.544, 55.9)),
    (0.497, 0.4, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.503, 2.1926e-02, 3.1384e-02, 1.9083e-01, -5.3127e-02, -1.6043e-02, 0.0, 0.0),
    2: (-30.0, -8.526e-03, 7.3296e-02, 5.3906e-01, -2.6114e-01, -8.5207e-01, 0.0, 0.0),
    4: (-0.83839, -1.2621e-01, 3.5521e-01, -3.9558e+00, 1.391e+01, -3.1694e+01, -1.4193e+00, 0.0),
    5: (0.61458, -9.8841e-01, 7.2107e-01, -5.394e+00, 8.6788e-01, 5.7676e-01, -1.0239e+01, 0.0),
    6: (-0.83409, -1.3598e+00, -2.6424e-01, -5.8306e+00, 1.4892e+01, -3.0491e+01, -1.7379e+01, 0.0),
    7: (-4.1818, -4.3285e-01, -1.7209e+00, 1.7604e+00, 1.07e+01, -5.0554e+01, 5.3468e+01, 0.0),
    8: (18.506, -1.0233e-01, -1.2346e+00, 4.2803e+00, -8.5988e+00, 1.948e-01, 3.3765e+01, -3.1765e+01),
    9: (-0.93396, 2.2755e-01, -1.9211e-01, 2.0479e+00, -7.3388e+00, 4.8408e+00, 1.234e+01, 0.0),
    10: (-2.6704, 3.2048e-01, 3.2656e-01, 3.378e+00, -2.0089e+01, 3.9138e+01, -3.2862e+01, 8.2948e+00),
    11: (-3.73, -2.8243e-02, 1.9418e+00, -5.06e+00, 8.7504e+00, -8.6884e+00, 3.4993e+00, -1.2708e-01),
    12: (-1.1654, -1.7204e+00, 4.0163e+00, -7.9344e+00, 1.0971e+01, -8.9379e+00, 3.8516e+00, -6.824e-01),
    13: (-4.8666, -5.9965e-01, 1.1662e+00, -1.8921e+00, 2.0176e+00, -1.3291e+00, 4.8737e-01, -7.519e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-2")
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

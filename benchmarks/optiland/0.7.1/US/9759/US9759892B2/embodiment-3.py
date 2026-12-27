"""US9759892B2/embodiment-3: wide-angle lens, 5 elements, 3.64 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.64 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.167, 0.6, (1.544, 55.9)),  # 1
    (2.113, 1.61, None),
    (-34.854, 2.381, (1.633, 23.4)),
    (-31.894, 0.638, None),
    (-60.848, 0.811, (1.544, 55.9)),  # 5
    (-3.857, -0.334, None),
    (INF, 2.962, None),  # 7: stop
    (4.415, 2.942, (1.544, 55.9)),
    (-2.8, 0.076, None),
    (-2.396, 0.5, (1.633, 23.4)),  # 10
    (-9.655, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 2.015, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -2.2595e-03, 1.9788e-04, -5.5565e-06, 2.4582e-08, 0.0),
    2: (-0.0090822, 2.0119e-06, -7.1324e-04, 2.0119e-04, -6.1518e-05, 0.0),
    3: (-53.641, 5.3448e-03, -6.0201e-04, -1.296e-04, 7.8286e-06, 0.0),
    4: (-99.0, 1.9352e-02, -9.1191e-04, -2.7338e-04, 6.851e-05, -1.8707e-11),
    5: (1.8101, 1.5801e-02, -1.9459e-03, -1.5932e-04, 5.7358e-05, 4.341e-18),
    6: (0.26604, -1.4035e-03, 9.2727e-05, -2.7524e-04, 4.3237e-05, 0.0),
    8: (-0.68369, -1.1598e-03, -3.9863e-05, 8.5417e-06, -3.3414e-06, 0.0),
    9: (-0.58869, 1.091e-03, 2.1956e-04, 7.3508e-05, -5.502e-06, 0.0),
    10: (-0.55103, 6.6192e-03, 5.4373e-04, -4.9342e-06, 2.4078e-06, 0.0),
    11: (-1.0, 5.1689e-03, 3.4214e-05, -1.5421e-05, 8.6233e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-3")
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

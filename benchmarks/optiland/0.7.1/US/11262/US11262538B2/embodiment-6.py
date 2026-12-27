"""US11262538B2/embodiment-6: miniature camera lens, 7 elements, 0.95 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 0.95 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.453, 1.01, (1.904, 31.4)),  # 1
    (3.221, 1.598, None),
    (4.529, 0.6, (1.544, 56)),
    (1.145, 1.672, None),
    (-2.366, 0.6, (1.544, 56)),  # 5
    (3.552, 0.04, None),
    (1.642, 1.447, (1.639, 23.5)),
    (-2.451, 0.35, None),
    (INF, 0.12, None),  # 9: stop
    (5.415, 0.608, (1.639, 23.5)),  # 10
    (0.676, 0.03, (1.485, 53.2)),
    (0.594, 2.482, (1.544, 56)),
    (-1.759, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.658, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-91.0, 2.5756e-03, 1.6755e-04, 5.0043e-06, 0.0),
    4: (-4.8376, 8.6193e-02, -3.2543e-02, 7.0724e-03, 0.0),
    5: (-3.3663, -9.0587e-02, 3.6234e-02, -4.6702e-03, 0.0),
    6: (-0.28032, -1.2485e-01, 3.3453e-02, -2.2316e-03, 0.0),
    7: (-3.447, -1.1196e-02, 9.572e-03, -3.2405e-03, 0.0),
    8: (-1.0039388, 1.2149e-01, -5.371e-02, 8.5247e-03, 0.0),
    10: (-9.4816, 9.2814e-02, -1.24e-01, 3.3452e-02, 2.3761e-02),
    11: (-2.0968, 1.5131e-01, -3.4859e-01, 1.6334e-01, -1.9811e-02),
    12: (-3.138, 5.4021e-01, -6.2414e-01, 2.3638e-01, -2.279e-02),
    13: (-2.1047, 1.473e-02, -3.264e-04, -5.0326e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262538B2/embodiment-6")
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

"""US9013812B2/example-2: wide-angle lens, 5 elements, 1.81 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.81 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.0, 0.492, (1.7725, 49.6)),  # 1
    (2.0, 1.531, None),
    (-4.261, 0.579, (1.497, 81.6)),
    (50.0, 1.054, None),
    (INF, 0.02, None),  # 5: stop
    (3.563, 2.51, (1.497, 81.6)),
    (-2.317, 0.32, None),
    (5.374, 2.211, (1.8061, 40.7)),
    (-2.139, 0.55, (1.9229, 20.9)),
    (23.86, 0.3, None),  # 10
    (INF, 0.5, (1.5163, 64.1)),
    (INF, 1.709, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.1006, 1.202e-01, -3.649e-02, 1.036e-02, -1.036e-03, 0.0, 0.0, 0.0),
    4: (0.0, 1.589e-01, -9.36e-03, -7.936e-03, 6.558e-03, 9.546e-03, 4.096e-03, -3.543e-03),
    6: (0.0, 1.114e-02, 1.291e-02, -1.037e-02, 3.039e-03, 0.0, 0.0, 0.0),
    7: (0.0, 4.497e-03, 1.453e-02, -6.108e-03, 1.583e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9013812B2/example-2")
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

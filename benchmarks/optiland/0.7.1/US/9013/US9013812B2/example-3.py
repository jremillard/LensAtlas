"""US9013812B2/example-3: wide-angle lens, 5 elements, 1.81 mm, f/2.2. Optiland 0.7.1.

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
    (6.435, 0.55, (1.8042, 46.5)),  # 1
    (1.898, 1.236, None),
    (-3.007, 0.516, (1.5312, 56)),
    (150.0, 1.0, None),
    (INF, 0.0, None),  # 5: stop
    (3.259, 2.6, (1.5312, 56)),
    (-2.466, 0.32, None),
    (4.347, 2.211, (1.7725, 49.6)),
    (-2.201, 0.55, (1.9229, 20.9)),
    (18.103, 0.15, None),  # 10
    (INF, 0.5, (1.5163, 64.1)),
    (INF, 1.644, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, 1.234e-01, -3.962e-02, 9.652e-03, -1.037e-03, 0.0, 0.0, 0.0),
    4: (0.0, 1.506e-01, -1.162e-03, -5.841e-03, 3.129e-03, 6.55e-03, 3.767e-03, -1.68e-03),
    6: (0.0, 1.086e-02, 1.191e-02, -1.117e-02, 2.39e-03, 0.0, 0.0, 0.0),
    7: (0.0, 5.589e-03, 1.365e-02, -6.439e-03, 1.599e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9013812B2/example-3")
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

"""US11125976B2/embodiment-2: wide-angle lens, 4 elements, 1.2 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.2 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.248, 0.192, (1.545, 56.1)),  # 1
    (-1.28, 0.173, None),
    (INF, 0.078, None),  # 3: stop
    (-4.19, 0.201, (1.66, 20.4)),
    (-13.363, 0.037, None),  # 5
    (191.105, 0.762, (1.544, 56)),
    (-0.599, 0.03, None),
    (0.76, 0.28, (1.66, 20.4)),
    (0.496, 0.43, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-24.372, 3.184e-01, -5.1676e-01, 3.7278e-01, -7.6265e-02, -1.0625e-02, 0.0, 0.0),
    2: (-83.778, 2.2917e-01, -5.0051e-01, 2.6504e-01, 3.653e-01, -2.95e-01, 0.0, 0.0),
    4: (-99.0, 6.1954e-01, -3.0153e+01, 2.4503e+02, -9.1926e+02, 0.0, 0.0, 0.0),
    5: (25.938, 1.6418e+00, -1.7828e+01, 6.7802e+01, -1.2208e+02, 0.0, 0.0, 0.0),
    6: (-99.0, 2.8603e+00, -2.2668e+01, 9.7724e+01, -2.3394e+02, 2.9263e+02, -1.4709e+02, 0.0),
    7: (-1.9697, -3.2141e-01, -1.7967e+00, 1.0888e+01, -3.0289e+01, 3.719e+01, -1.0118e+01, 0.0),
    8: (-2.9856, -1.8614e-01, -1.4373e+00, 1.6568e+00, 7.219e+00, -2.8164e+01, 3.46e+01, -1.4218e+01),
    9: (-1.6406, -1.0961e+00, 1.6463e+00, -2.0156e+00, 1.5661e+00, -7.0618e-01, 1.515e-01, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125976B2/embodiment-2")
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

"""US9557534B1/embodiment-5: wide-angle lens, 6 elements, 3.21 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.21 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.836, 0.633, (1.544, 55.9)),  # 1
    (2.066, 1.682, None),
    (-8.072, 1.495, (1.544, 55.9)),
    (-4.411, 0.08, None),
    (INF, -0.04, None),  # 5: stop
    (2.826, 1.657, (1.544, 55.9)),
    (-2.233, 0.1, None),
    (-100.0, 0.391, (1.639, 23.5)),
    (2.151, 0.293, None),
    (-100.0, 0.877, (1.544, 55.9)),  # 10
    (-2.888, 1.593, None),
    (-4.911, 0.478, (1.544, 55.9)),
    (7.715, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.191, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.72993, 1.4746e-02, -4.0198e-03, 3.217e-04, -8.581e-06, 0.0, 0.0, 0.0),
    2: (-0.44819, 3.6077e-02, 3.0588e-03, -4.3961e-03, 1.8803e-03, -3.1179e-04, 0.0, 0.0),
    3: (-70.859, -1.7092e-02, 2.3448e-03, -1.8404e-03, -1.6826e-04, 1.3044e-04, 0.0, 0.0),
    4: (-2.7583, -1.6435e-02, 1.2475e-03, -3.5526e-04, 1.1688e-04, 1.1775e-04, 0.0, 0.0),
    6: (0.68286, -1.5535e-02, 2.9194e-03, -4.9188e-03, 2.0479e-03, -5.6253e-04, 0.0, 0.0),
    7: (-0.51436, 2.4733e-02, -1.5489e-02, 2.6554e-03, 3.456e-04, -2.0235e-04, 0.0, 0.0),
    8: (-74.535, -1.226e-01, 7.5842e-02, -5.5004e-02, 2.6164e-02, -6.2168e-03, 5.9663e-04, 0.0),
    9: (-10.232, -2.2639e-02, 2.7206e-02, -1.4091e-02, 4.3509e-03, -6.7696e-04, 3.9251e-05, 0.0),
    10: (54.872, 1.7569e-03, 8.8593e-03, 2.8537e-03, -3.2544e-03, 1.0039e-03, -1.1138e-04, 0.0),
    11: (-0.80147, 4.3478e-03, -1.5308e-03, 5.0148e-03, -1.9549e-03, 6.2616e-04, -7.8652e-05, 0.0),
    12: (-0.057902, -2.718e-02, 3.4637e-03, 1.2827e-03, -4.0005e-04, 4.0759e-05, -1.2459e-06, -1.7245e-08),
    13: (-58.479, -7.2582e-03, -1.5857e-03, 5.607e-04, -8.5071e-05, 7.764e-06, -4.8145e-07, 1.4944e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557534B1/embodiment-5")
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

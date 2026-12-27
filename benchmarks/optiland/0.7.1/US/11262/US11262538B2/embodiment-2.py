"""US11262538B2/embodiment-2: wide-angle lens, 7 elements, 0.71 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 0.71 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.992, 1.01, (1.603, 60.7)),  # 1
    (7.572, 0.408, None),
    (2.908, 0.802, (1.53, 55.8)),
    (0.876, 3.325, None),
    (-4.249, 0.935, (1.53, 55.8)),  # 5
    (4.135, 0.088, None),
    (2.404, 1.047, (1.65, 21.5)),
    (-2.396, 0.149, None),
    (INF, 0.01, None),  # 9: stop
    (3.581, 0.412, (1.669, 19.4)),  # 10
    (0.719, 0.03, (1.485, 53.2)),
    (0.585, 2.94, (1.544, 55.9)),
    (-1.059, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.1, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.151, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.772, 8.1502e-03, -6.4687e-04, 1.5937e-05, -5.535e-08, -1.6985e-09),
    2: (2.0539, 2.821e-03, -7.8739e-04, 4.3054e-05, -9.583e-07, 0.0),
    3: (-1.5884, -9.0289e-03, 4.3437e-04, -1.8229e-05, 4.5414e-07, 0.0),
    4: (-0.91235, -1.8929e-02, 3.8328e-02, -1.569e-02, 1.4004e-03, 0.0),
    5: (8.7447, -8.3548e-03, -4.1704e-03, -1.8658e-02, 1.03e-02, 0.0),
    6: (-99.0, -7.8925e-02, -1.0988e-01, 1.0334e-01, -2.8802e-02, 0.0),
    7: (-19.491, 7.4426e-02, -1.3515e-02, 7.3414e-03, 0.0, 0.0),
    8: (-8.6809, 4.5273e-01, -5.3492e-01, 1.3573e+00, -1.8142e+00, 9.1796e-01),
    10: (25.863, 4.2463e-01, -9.0549e-01, 1.7149e+00, -2.345e+00, 0.0),
    11: (-0.54853, -3.488e-01, 5.5311e-01, 9.1233e-01, -1.2407e+00, 0.0),
    12: (-1.6199, -6.2951e-01, 2.3002e+00, -1.5378e+00, 2.2341e-01, 0.0),
    13: (-3.589, 2.5691e-02, 4.2113e-02, -2.8952e-02, 9.9568e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262538B2/embodiment-2")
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

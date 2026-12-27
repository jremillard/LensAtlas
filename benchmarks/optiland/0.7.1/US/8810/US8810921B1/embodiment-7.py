"""US8810921B1/embodiment-7: miniature camera lens, 5 elements, 2.82 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.82 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.843, 0.311, (1.514, 56.8)),  # 1
    (1.783, 0.069, None),
    (INF, 0.032, None),  # 3: stop
    (1.625, 0.38, (1.544, 55.9)),
    (16.013, 0.293, None),  # 5
    (-3.319, 0.318, (1.639, 23.5)),
    (24.85, 0.078, None),
    (-2.857, 0.867, (1.514, 56.8)),
    (-0.734, 0.231, None),
    (1.555, 0.352, (1.542, 41.8)),  # 10
    (0.662, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.943, 1.6464e-01, 1.3533e-02, -1.5575e+00, 6.752e+00, -1.4938e+01, 1.6594e+01, -7.46e+00),
    2: (-9.7245, -1.6063e-01, -1.7625e-01, 9.989e-01, -3.8559e+00, 5.9804e+00, -3.3622e+00, 3.6972e-01),
    4: (-6.7286, -1.7254e-01, -3.3686e-01, 7.6936e-01, -3.6923e+00, 6.3774e+00, -3.9674e+00, 6.7045e-01),
    5: (4.9976, -2.4961e-01, -2.7965e-01, 6.1107e-02, -1.1995e+00, 3.9247e+00, -3.4697e+00, 1.1245e+00),
    6: (4.9089, -3.9911e-01, -6.3042e-01, 1.3675e+00, -3.219e+00, 8.1078e+00, -8.3968e+00, 3.1096e+00),
    7: (-23.67, -1.4002e-01, 4.0551e-01, -2.0744e+00, 3.8167e+00, -3.2486e+00, 1.2765e+00, -1.6501e-01),
    8: (-4.9061, 1.2448e-01, 6.9127e-01, -3.2389e+00, 5.6032e+00, -4.7949e+00, 2.071e+00, -3.6334e-01),
    9: (-3.1243, -2.9114e-01, 3.1123e-01, -2.4032e-01, 7.1085e-02, 1.3609e-01, -9.5659e-02, 1.4495e-02),
    10: (-0.45274, -3.3285e-01, 1.7854e-01, -8.1438e-02, 2.75e-02, -7.0051e-03, 1.183e-03, -1.0783e-04),
    11: (-3.4531, -1.7072e-01, 1.1118e-01, -5.7636e-02, 2.0164e-02, -4.4314e-03, 5.3688e-04, -2.5912e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8810921B1/embodiment-7")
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

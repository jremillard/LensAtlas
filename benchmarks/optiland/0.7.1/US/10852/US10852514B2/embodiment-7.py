"""US10852514B2/embodiment-7: miniature camera lens, 5 elements, 3.55 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.55 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.274, None),  # 1: stop
    (1.429, 0.577, (1.545, 56.1)),
    (4.919, 0.055, None),
    (6.117, 0.21, (1.669, 19.4)),
    (3.253, 0.17, None),  # 5
    (INF, 0.157, None),
    (-200.0, 0.395, (1.544, 56)),
    (-48.625, 0.387, None),
    (19.391, 0.442, (1.544, 56)),
    (-2.537, 0.905, None),  # 10
    (-2.455, 0.394, (1.534, 55.9)),
    (2.995, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.14, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.87241, -4.1193e-02, -1.3638e-02, -6.0694e-02, -1.7714e-02, 1.0249e-01, -1.375e-01, 0.0, 0.0, 0.0),
    3: (-3.345, -2.8922e-01, 3.3955e-01, 6.4088e-01, -2.736e+00, 3.405e+00, -1.5323e+00, 0.0, 0.0, 0.0),
    4: (-70.627, -2.982e-01, 5.3461e-01, 9.4852e-01, -4.2181e+00, 5.3943e+00, -2.4156e+00, 0.0, 0.0, 0.0),
    5: (0.0039968, -1.1503e-01, 4.6014e-01, -1.8345e-01, 2.5206e-01, -2.4875e+00, 4.8489e+00, -2.7735e+00, 0.0, 0.0),
    7: (0.0, -2.1415e-01, -5.4606e-02, 8.7537e-01, -3.0693e+00, 4.9461e+00, -4.0351e+00, 1.2942e+00, 0.0, 0.0),
    8: (0.0, -2.1666e-01, 6.0984e-02, 5.1488e-02, -5.1635e-01, 9.7368e-01, -8.4828e-01, 2.8873e-01, 0.0, 0.0),
    9: (4.3569, -5.14e-02, -9.6376e-02, 1.3659e-01, -2.2941e-01, 2.7025e-01, -2.0831e-01, 9.7345e-02, -2.4152e-02, 2.4108e-03),
    10: (-9.0871, -2.6523e-02, -6.631e-02, 1.2167e-01, -1.5847e-01, 1.3064e-01, -5.8498e-02, 1.3398e-02, -1.3367e-03, 2.7443e-05),
    11: (-1.0, -1.4414e-01, 4.7808e-02, 9.8638e-03, -6.1548e-03, 6.0402e-04, 1.4699e-04, -4.2155e-05, 3.9662e-06, -1.3491e-07),
    12: (-0.10029, -1.4997e-01, 6.6999e-02, -2.5863e-02, 7.2698e-03, -1.3897e-03, 1.6345e-04, -9.99e-06, 1.7848e-07, 5.2457e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

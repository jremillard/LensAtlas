"""US10768394B2/embodiment-3: miniature camera lens, 4 elements, 2.33 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 2.33 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.969, 0.167, (1.564, 30.2)),  # 1
    (-1.013, -0.099, None),
    (INF, 0.378, None),  # 3: stop
    (-66.506, 0.597, (1.534, 62.9)),
    (187.496, 0.644, None),  # 5
    (1.914, 1.294, (1.535, 56)),
    (-1.152, 0.533, None),
    (-0.533, 0.983, (1.618, 22.5)),
    (-0.796, 0.853, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.7127, 1.5343e-01, 9.8776e-02, -3.8615e-01, 6.266e-01, 0.0, 0.0, 0.0),
    2: (1.2562, 4.1382e-01, 7.1032e-01, -1.1958e+00, 3.9484e+00, 0.0, 0.0, 0.0),
    4: (53.533, -4.3869e-01, 1.0544e-01, 5.8565e-01, -3.9238e+00, 4.346e+00, 0.0, 0.0),
    5: (-99.0, -5.7129e-01, 5.1366e-01, -1.107e+00, 1.8482e+00, -1.9529e+00, 8.1758e-01, 0.0),
    6: (-3.3123, -1.218e-01, -9.4496e-02, 1.6148e-01, -2.9314e-01, 2.1982e-01, -5.1148e-02, 0.0),
    7: (-0.8387, 1.6798e-01, -2.2911e-01, 1.1702e-01, -1.3902e-02, -1.4116e-02, 5.5634e-03, 0.0),
    8: (-2.0421, 2.6292e-03, -1.1546e-01, 1.5383e-01, -7.8205e-02, 1.9236e-02, -1.8698e-03, 0.0),
    9: (-2.2389, 1.8461e-02, -2.6747e-02, 1.5007e-02, -4.8637e-03, 5.9645e-04, 7.3573e-05, -1.7674e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-3")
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

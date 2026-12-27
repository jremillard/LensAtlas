"""US10802251B2/embodiment-5: camera lens, 5 elements, 10.9 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.9 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.599, None),  # 1: stop
    (3.388, 1.852, (1.545, 56)),
    (-7.01, 0.322, None),
    (-2.729, 2.161, (1.584, 28.2)),
    (-19.84, 0.05, None),  # 5
    (5.268, 1.22, (1.66, 20.4)),
    (16.773, -0.132, None),
    (INF, 0.283, None),
    (-154.059, 0.191, (1.66, 20.4)),
    (11.224, 0.438, None),  # 10
    (-112.565, 0.387, (1.639, 23.3)),
    (12.747, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.715, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.2992, -3.3168e-03, -1.0078e-03, 1.0915e-03, -7.9231e-04, 2.1708e-04, -2.4453e-05, 0.0),
    3: (-8.1362, 2.5958e-02, -8.4262e-03, 3.4622e-03, -2.072e-03, 3.5626e-04, -8.1109e-06, 0.0),
    4: (-1.3838, 5.4306e-02, -2.4645e-02, 8.3363e-03, -2.9022e-03, 4.5991e-04, -9.5991e-06, 0.0),
    5: (42.495, 5.3319e-02, -5.1477e-02, 1.9297e-02, -1.1781e-03, -7.5071e-04, 1.7726e-04, 0.0),
    6: (0.26056, 1.1826e-02, -2.7967e-02, 7.8142e-03, 2.5552e-03, -1.3236e-03, 1.7898e-04, 0.0),
    7: (-35.523, -8.8314e-02, 4.5923e-02, -1.6601e-02, 1.6542e-03, -3.981e-04, 2.658e-04, 0.0),
    9: (-1.0, -1.1828e-01, 6.9237e-02, -9.0305e-03, 1.2023e-02, -2.9045e-02, 1.5289e-02, -2.4173e-03),
    10: (-29.068, -6.4849e-02, 5.4471e-02, -2.1634e-02, 3.5373e-02, -3.9457e-02, 1.6673e-02, -2.3891e-03),
    11: (-1.0, -9.3869e-02, 3.2145e-02, -7.0581e-02, 1.1737e-01, -8.7094e-02, 2.922e-02, -3.6438e-03),
    12: (48.833, -7.4399e-02, 1.8281e-02, -1.0411e-02, 1.4314e-02, -1.0406e-02, 3.2588e-03, -3.6817e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-5")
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

"""US10310230B2/embodiment-7: camera lens, 5 elements, 11.2 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.2 / 3.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.33, None),  # 1: stop
    (3.61, 1.8, (1.545, 56.1)),
    (-6.635, 0.104, None),
    (-3.57, 0.4, (1.601, 29.4)),
    (5.617, 0.374, None),  # 5
    (3.113, 1.769, (1.567, 40.2)),
    (5.083, 0.05, None),
    (4.346, 0.929, (1.661, 20.3)),
    (6.867, 0.694, None),
    (18.672, 0.485, (1.574, 37.1)),  # 10
    (5.612, 0.05, None),
    (INF, 1.21, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.016, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.66276, -1.7332e-03, -1.0592e-04, -1.9814e-04, 2.1607e-05, -9.3697e-06, 0.0, 0.0),
    3: (0.69507, 2.2509e-02, -1.3309e-02, -2.3458e-03, 3.451e-03, -9.6909e-04, 8.8851e-05, 0.0),
    4: (-1.084, 6.4024e-02, -5.4156e-02, 3.0476e-02, -1.1598e-02, 3.2678e-03, -5.9422e-04, 4.7615e-05),
    5: (-88.223, 6.2819e-02, -1.0036e-01, 8.746e-02, -4.5996e-02, 1.58e-02, -3.0966e-03, 2.5221e-04),
    6: (-5.079, -1.2803e-02, -8.3141e-03, 2.8663e-03, 2.9613e-03, -1.2205e-03, 1.2923e-04, 0.0),
    7: (1.5635, -4.613e-02, 4.49e-02, -4.2778e-02, 2.5724e-02, -7.4905e-03, 8.6649e-04, 0.0),
    8: (0.77367, -4.207e-02, 5.8539e-02, -4.4215e-02, 2.106e-02, -5.5464e-03, 5.8052e-04, 0.0),
    9: (12.783, -3.0276e-02, 4.0139e-02, -1.6761e-02, 3.7524e-03, -1.0122e-03, 1.8844e-04, 0.0),
    10: (-68.774, -1.3488e-01, 4.9365e-02, -8.2776e-03, -2.2998e-03, 8.6526e-04, 0.0, 0.0),
    11: (-8.8209, -1.0406e-01, 4.5678e-02, -1.5659e-02, 3.0159e-03, -2.4525e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-7")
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

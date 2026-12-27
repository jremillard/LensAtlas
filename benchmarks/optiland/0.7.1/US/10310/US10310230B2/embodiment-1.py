"""US10310230B2/embodiment-1: camera lens, 5 elements, 11.3 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.3 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (3.68, 1.89, (1.545, 56.1)),
    (-10.853, 0.266, None),
    (-4.102, 0.665, (1.614, 26)),
    (14.286, 0.604, None),  # 5
    (3.558, 0.791, (1.614, 26)),
    (6.032, 0.103, None),
    (INF, 0.05, None),
    (12.139, 1.884, (1.661, 20.3)),
    (14.285, 0.655, None),  # 10
    (-33.506, 0.529, (1.566, 37.4)),
    (10.999, 1.26, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.33065, -1.5427e-03, 3.7707e-04, -3.3532e-04, 3.8085e-05, -2.7598e-06, 0.0, 0.0),
    3: (-3.528, 5.7539e-03, 8.5424e-03, -1.3501e-02, 6.5974e-03, -1.4583e-03, 1.2467e-04, 0.0),
    4: (-1.1941, 3.5148e-02, -1.1335e-02, 9.5068e-04, 6.0018e-04, 2.1666e-04, -1.7625e-04, 2.5424e-05),
    5: (5.4384, -6.8295e-03, -1.0853e-02, 1.7323e-02, -9.9571e-03, 3.8295e-03, -8.7628e-04, 8.4833e-05),
    6: (-7.5697, -3.921e-02, 3.0318e-03, 6.527e-03, -1.7134e-03, 9.9917e-05, 1.2709e-06, 0.0),
    7: (-1.1485, -8.6474e-02, 9.5575e-02, -6.4803e-02, 2.4471e-02, -4.6634e-03, 3.2498e-04, 0.0),
    9: (9.3638, -4.2916e-02, 8.3574e-02, -6.4022e-02, 2.4092e-02, -4.6007e-03, 3.3736e-04, 0.0),
    10: (-10.0, -3.9341e-03, 2.1186e-02, -1.3902e-02, 4e-03, -5.87e-04, 5.5005e-05, 0.0),
    11: (50.0, -8.2298e-02, 3.2416e-02, -1.1031e-02, 1.1179e-03, 7.4587e-05, 0.0, 0.0),
    12: (13.151, -7.0622e-02, 2.4896e-02, -8.7848e-03, 1.7315e-03, -1.4828e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-1")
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

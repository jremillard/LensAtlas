"""US12271053B2/embodiment-4: wide-angle lens, 4 elements, 2.19 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.19 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.548, 0.58, (1.787, 46.6)),  # 1
    (2.0095, 2.715, None),
    (2.9988, 1.389, (1.787, 46.6)),
    (-7.175, -0.034, None),
    (INF, 0.774, None),  # 5: stop
    (-2.4986, 1.083, (1.656, 18.4)),
    (-1.9647, 0.05, None),
    (15.514, 0.514, (1.535, 56)),
    (10.3144, 2.0, None),
    (INF, 0.7, (1.508, 64.2)),  # 10
    (INF, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (-2.8265, -4.76500775e-02, 2.89228485e-02, -4.74914944e-02, 5.4187808e-02, -2.85891566e-02, 5.84091909e-03),
    7: (-4.81173, -2.85903658e-02, 1.11722607e-02, -4.37850263e-03, 2.37862885e-03, 2.29063333e-05, -1.03536113e-04),
    8: (22.6876, 1.55189214e-02, -9.51119064e-03, 1.3797488e-03, 1.02257057e-03, -2.97627636e-04, 2.26626673e-05),
    9: (10.3939, -3.10408895e-02, 1.60635285e-02, -6.65267645e-03, 1.72322067e-03, -1.46855161e-04, -7.2236936e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-4")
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

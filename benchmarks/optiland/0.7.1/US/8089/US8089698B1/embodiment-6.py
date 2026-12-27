"""US8089698B1/embodiment-6: wide-angle lens, 4 elements, 0.49 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.49 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.09, 2.15, (1.543, 56.5)),  # 1
    (0.55012, 1.798, None),
    (1.7732, 2.557, (1.634, 23.8)),
    (-31.8267, 0.279, None),
    (INF, 0.101, None),  # 5: stop
    (-563.2503, 0.5, (1.583, 30.2)),
    (227.3873, 0.05, None),
    (1.49852, 0.765, (1.544, 55.9)),
    (-1.06874, 0.273, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (5.96032, -8.41174e-04, 8.05109e-06, 4.43143e-08, -7.48853e-10),
    2: (-0.921045, -1.09244e-01, 1.59683e-02, 2.92554e-03, -1.3959e-04),
    3: (-0.0129992, -1.56519e-02, 4.97525e-03, 9.53285e-04, 0.0),
    4: (-401.709, 1.22624e-01, -1.46459e-01, 2.06574e-01, -3.3119e-04),
    6: (0.0, -7.31884e-02, -4.84289e-01, 3.15253e+00, 1.66493e-02),
    7: (-19160.2, -2.89925e-01, -1.60077e-01, 1.38228e-01, -1.3813e-01),
    8: (0.0, -1.88957e-01, 1.09666e-01, 6.32483e-03, 2.42884e-02),
    9: (0.0, 4.29897e-01, 5.07014e-02, -8.03101e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8089698B1/embodiment-6")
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

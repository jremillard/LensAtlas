"""US10386605B2/embodiment-4: camera lens, 5 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.413, None),  # 1: stop
    (3.202, 1.676, (1.544, 55.9)),
    (-5.549, 0.222, None),
    (-1.975, 0.832, (1.639, 23.5)),
    (-7.515, 0.148, None),  # 5
    (10.73, 0.915, (1.66, 20.4)),
    (-2.561, 0.1, None),
    (-6.71, 0.5, (1.639, 23.5)),
    (2.508, 0.555, None),
    (4.237, 0.561, (1.544, 55.9)),  # 10
    (5.453, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 4.233, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.75216, -5.6388e-04, -8.7061e-04, -4.1063e-05, 1.7746e-05, -1.6361e-05, 0.0),
    3: (-1.5318, 3.5825e-02, -2.3164e-02, 6.8588e-03, -1.4079e-03, 1.5797e-04, 0.0),
    4: (-7.7246, 5.541e-02, -3.8295e-02, 1.353e-02, -2.8451e-03, 3.1215e-04, 0.0),
    5: (-99.0, 9.2546e-02, -2.3575e-02, -2.028e-02, 1.2971e-02, -2.975e-03, 3.2115e-04),
    6: (27.03, -1.8601e-02, 3.2093e-02, -2.6895e-02, 3.2294e-03, 1.9362e-03, -3.7463e-04),
    7: (-3.5899, 2.5917e-02, 5.8681e-03, -2.0723e-02, 1.0425e-02, -2.233e-03, 2.0654e-04),
    8: (-5.1682, 6.7838e-02, -4.9099e-02, 1.225e-02, -1.3325e-03, 1.5795e-04, 0.0),
    9: (-1.5545, -4.6324e-02, -6.0584e-03, 1.2653e-02, -7.1867e-03, 1.7733e-03, -4.0985e-06),
    10: (-19.541, -5.1589e-02, -1.1974e-02, 7.5396e-03, -3.5774e-03, 9.0815e-04, 0.0),
    11: (4.3337, -6.2643e-02, 4.3553e-03, -7.8621e-04, 4.4819e-04, -8.8343e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386605B2/embodiment-4")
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

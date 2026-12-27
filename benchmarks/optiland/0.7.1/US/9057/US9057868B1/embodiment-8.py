"""US9057868B1/embodiment-8: miniature camera lens, 5 elements, 2.96 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.96 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.91, 0.37, (1.544, 56.5)),
    (3.96, 0.28, None),
    (3.9, 0.24, (1.642, 22)),
    (1.87, 0.07, None),  # 5
    (2.26, 0.42, (1.544, 56.5)),
    (14.08, 0.43, None),
    (-2.73, 0.58, (1.544, 56.5)),
    (-0.82, 0.03, None),
    (2.0, 0.54, (1.544, 56.5)),  # 10
    (0.68, 0.49, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-4.322, 5.6627e-02, 4.6889e-02, -3.4957e-01, 6.4151e-01, -5.2642e-01, -8.1936e-03, 0.0, 0.0),
    3: (9.0346, -1.1134e-01, 2.4916e-02, -3.471e-01, 4.6219e-01, -4.4133e-01, 4.5367e-02, 0.0, 0.0),
    4: (14.783, -3.6132e-01, 1.2928e-01, -3.9709e-01, 1.8111e-01, -1.2826e-01, 6.0881e-02, 0.0, 0.0),
    5: (-18.529, -7.4377e-02, -3.5593e-02, -3.9444e-02, -8.8142e-04, 3.2147e-02, -1.1613e-02, 0.0, 0.0),
    6: (-22.949, 5.1061e-02, 2.3072e-02, -4.5985e-02, 5.8832e-03, 2.1272e-02, -1.3319e-02, 0.0, 0.0),
    7: (-80.0, -1.3372e-02, 1.1915e-02, -1.1106e-02, 1.7444e-02, -1.42e-02, 2.3289e-03, 0.0, 0.0),
    8: (3.162, 1.4676e-01, -1.3638e-01, 1.4037e-01, -6.5616e-02, -1.4902e-05, 8.0558e-03, -4.0667e-04, 0.0),
    9: (-3.456, -1.0651e-01, 7.567e-02, -3.089e-02, 2.4037e-02, 6.095e-04, -3.7277e-03, 3.7583e-04, 0.0),
    10: (-10.764, -9.7755e-02, 1.6499e-02, -3.4301e-04, 7.3212e-04, -1.9896e-04, -1.4783e-05, 8.7955e-06, -7.5602e-07),
    11: (-4.2786, -7.3042e-02, 2.5778e-02, -7.4867e-03, 1.3193e-03, -9.1559e-05, -1.2108e-05, 2.9142e-06, -1.6923e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9057868B1/embodiment-8")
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

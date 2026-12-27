"""US9995908B2/embodiment-1: miniature camera lens, 4 elements, 3.3 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.183, None),  # 1: stop
    (1.603, 0.707, (1.544, 55.9)),
    (18.783, 0.385, None),
    (-2.024, 0.341, (1.66, 20.4)),
    (-10.356, 0.061, None),  # 5
    (INF, 0.15, None),
    (1.939, 0.459, (1.544, 55.9)),
    (INF, 0.531, None),
    (1.51, 0.45, (1.535, 55.8)),
    (0.947, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3672, -2.4943e-02, 3.8686e-01, -1.5985e+00, 3.0879e+00, -3.0551e+00, 1.1559e+00, 0.0),
    3: (45.221, -1.5127e-01, 2.5294e-01, -1.2711e+00, 2.2255e+00, -1.8188e+00, 5.6725e-01, 0.0),
    4: (-27.342, -8.0643e-01, 1.5819e+00, -3.1852e+00, 5.3358e+00, -4.4747e+00, 1.4006e+00, 0.0),
    5: (-67.635, -4.7233e-01, 3.4403e-01, 6.0527e-01, -1.5083e+00, 1.6395e+00, -6.4596e-01, 0.0),
    7: (-4.6766, -9.5238e-02, -2.6356e-01, 5.971e-01, -5.8762e-01, 3.14e-01, -9.0022e-02, 1.0952e-02),
    8: (0.0, 8.0427e-02, -3.6992e-01, 4.5983e-01, -2.9297e-01, 1.0514e-01, -2.0384e-02, 1.6476e-03),
    9: (-3.6958, -3.5254e-01, 2.2819e-02, 1.0726e-01, -5.6376e-02, 1.2923e-02, -1.4521e-03, 6.513e-05),
    10: (-3.4329, -2.2334e-01, 9.4139e-02, -2.3562e-02, 2.6692e-03, 1.4033e-04, -6.1356e-05, 3.9444e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9995908B2/embodiment-1")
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

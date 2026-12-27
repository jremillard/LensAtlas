"""US9036277B2/example-3: wide-angle lens, 5 elements, 2.82 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.82 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.0, 0.6, (1.535, 56.1)),  # 1
    (3.343, 0.638, None),
    (3.903, 0.6, (1.535, 56.1)),
    (1.813, 1.556, None),
    (4.338, 1.135, (1.535, 56.1)),  # 5
    (-5.834, 0.853, None),  # 6: stop
    (3.24, 1.356, (1.535, 56.1)),
    (-1.877, 0.085, None),
    (-1.83, 0.3, (1.634, 23.9)),
    (-6.42, 0.7, None),  # 10
    (INF, 0.7, (1.517, 64.1)),
    (INF, 2.177, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -2.242e-03, 1.294e-04),
    2: (0.0, 2.039e-03, 5.002e-04),
    3: (0.0, -5.092e-02, 3.136e-03),
    4: (0.0, -7.343e-02, 4.92e-03),
    5: (0.0, -1.474e-02, 9.732e-04),
    6: (0.0, -2.884e-02, 4.104e-03),
    7: (0.0, -2.625e-02, -2.489e-03),
    8: (0.0, 2.021e-02, 2.992e-03),
    9: (0.0, 4.532e-02, -2.776e-05),
    10: (0.0, 2.245e-02, -6.487e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036277B2/example-3")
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

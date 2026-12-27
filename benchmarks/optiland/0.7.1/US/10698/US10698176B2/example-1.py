"""US10698176B2/example-1: wide-angle lens, 4 elements, 3.43 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 3.43 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.0, 0.5, (1.5346, 56.1)),  # 1
    (2.008, 1.154, None),
    (-19.627, 1.816, (1.5346, 56.1)),
    (-4.459, -0.132, None),  # 4: stop
    (INF, 1.552, None),  # 5
    (2.968, 1.859, (1.5346, 56.1)),
    (-2.081, 0.081, None),
    (-3.11, 0.397, (1.6503, 21.5)),
    (65.466, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 3.915, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.603e-02, -8.159e-03, 1.557e-03, -4.678e-04),
    4: (-4.387, -3.696e-02, 4.489e-03, -9.314e-04, 1.125e-04),
    6: (0.0, -1.596e-02, 2.626e-03, -2.849e-04, 4.258e-05),
    7: (-0.1568, 6.939e-03, 1.374e-02, -3.804e-03, 4.79e-04),
    8: (0.0, -3.116e-02, 2.349e-02, -6.777e-03, 6.236e-04),
    9: (0.0, -1.861e-02, 8.021e-03, -2.004e-03, 1.796e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698176B2/example-1")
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

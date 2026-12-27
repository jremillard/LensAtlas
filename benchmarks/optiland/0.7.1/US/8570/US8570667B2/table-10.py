"""US8570667B2/table-10: miniature camera lens, 3 elements, 4.23 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.11, None),  # 1: stop
    (-45.6621, 1.375, (1.544, 55.9)),
    (-1.62392, 0.887, None),
    (-0.50234, 0.374, (1.65, 21.4)),
    (-1.02072, 0.099, None),  # 5
    (2.04691, 1.119, (1.535, 56.3)),
    (-5.6815, 1.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.496, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -3.43763e-02, -1.0352e-01, 2.75882e-01, -3.57807e-01, -3.76931e-03, 2.00702e-01, 0.0),
    3: (-0.611697, -1.9991e-02, -9.93063e-03, 7.3164e-03, -7.82644e-04, 2.90388e-03, -5.67984e-03, 1.49959e-03),
    4: (-1.73835, -3.74805e-02, 3.66598e-02, -2.87157e-03, 8.35289e-03, -9.0003e-03, 1.52213e-03, 0.0),
    5: (-2.92879, -1.79518e-02, 1.12699e-02, -3.26537e-03, 7.87304e-05, 3.70979e-04, -1.27107e-04, 0.0),
    6: (-13.3744, 1.16914e-02, -1.24783e-03, -5.52637e-04, -4.52673e-05, 2.18679e-05, -4.58971e-06, 0.0),
    7: (0.0, 4.3967e-02, -3.76322e-03, -2.88767e-04, -1.73528e-04, 5.16911e-05, -3.86435e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-10")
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

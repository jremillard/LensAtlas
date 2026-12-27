"""US10641991B2/example-6: miniature camera lens, 6 elements, 5.38 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.38 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.796, 0.743, (1.5348, 55.7)),  # 1: stop
    (-237.476, 0.027, None),
    (4.747, 0.19, (1.6422, 22.4)),
    (2.168, 0.528, None),
    (-33.836, 0.558, (1.5348, 55.7)),  # 5
    (-6.563, 0.24, None),
    (-2.281, 0.362, (1.5348, 55.7)),
    (-1.964, 0.538, None),
    (53.877, 0.626, (1.6142, 25.6)),
    (-65.583, 0.3, None),  # 10
    (-2.467, 0.6, (1.5348, 55.7)),
    (-61.28, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.883, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.18e-03, 7.591e-03, -6.415e-03, 4.487e-03, -2.45e-03, 1.48e-03, -1.126e-04),
    2: (0.0, -5.061e-02, 2.159e-01, -3.658e-01, 3.9e-01, -2.638e-01, 1.08e-01, -2.078e-02),
    3: (0.0, -1.493e-01, 3.344e-01, -4.461e-01, 3.709e-01, -1.63e-01, 2.84e-02, -1.681e-03),
    4: (0.0, -9.835e-02, 1.528e-01, -1.052e-01, 2.202e-02, 6.488e-02, -5.128e-02, 9.866e-03),
    5: (0.0, -4.918e-02, -7.901e-03, -2.6e-02, 5.178e-02, -4.268e-02, 2.471e-02, -6.162e-03),
    6: (0.0, -7.796e-02, 5.121e-03, -4.928e-02, -4.239e-03, 6.589e-02, -4.497e-02, 8.526e-03),
    7: (0.0, -1.874e-02, 1.084e-01, -1.695e-01, 1.229e-01, -3.36e-02, -1.081e-03, 1.589e-04),
    8: (0.0, 1.605e-02, 8.546e-02, -4.277e-02, 1.433e-02, -4.737e-03, 8.052e-04, 1.177e-05),
    9: (0.0, -1.26e-01, 1.032e-01, -5.536e-02, 1.18e-02, 4.057e-04, -9.07e-04, 1.638e-04),
    10: (0.0, -1.39e-01, 8.535e-02, -2.667e-02, 2.674e-03, 4.058e-04, -1.2e-04, 8.288e-06),
    11: (0.0, -5.872e-02, 3.882e-02, -7.627e-03, 7.264e-04, -1.096e-05, -6.178e-06, 7.132e-07),
    12: (0.0, -2.133e-03, -4.516e-03, 7.911e-04, -3.611e-05, -3.464e-06, 3.381e-07, -7.83e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10641991B2/example-6")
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

"""US9435985B2/embodiment-4: wide-angle lens, 5 elements, 2.61 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.61 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.301, 0.3, (1.544, 55.9)),  # 1
    (3.434, 0.708, None),
    (INF, 0.036, None),  # 3: stop
    (4.251, 0.552, (1.544, 55.9)),
    (-2.058, 0.39, None),  # 5
    (-1.442, 0.25, (1.639, 23.5)),
    (-11.298, 0.046, None),
    (-6.543, 1.114, (1.544, 55.9)),
    (-0.742, 0.035, None),
    (1.925, 0.555, (1.544, 55.9)),  # 10
    (0.637, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.9085, 7.5263e-02, -3.3172e-02, -2.006e-02, 5.3138e-02, -4.6705e-02, 1.1954e-02, 0.0),
    2: (-84.208, 3.1033e-01, -5.7483e-01, 8.3829e-01, -8.0969e-01, 3.8528e-01, -6.9581e-02, 0.0),
    4: (-90.0, -2.3441e-02, -3.3015e-01, -1.068e+00, 2.4525e+00, -7.1247e+00, 0.0, 0.0),
    5: (2.8391, -2.8323e-01, 1.6384e-01, -1.9718e+00, 4.3545e+00, -4.8141e+00, 0.0, 0.0),
    6: (-2.4884, -6.4052e-01, 2.1203e-01, 4.0849e-02, 2.0864e-01, -2.352e-02, 0.0, 0.0),
    7: (-68.86, -2.6123e-01, 3.768e-02, 3.2942e-01, -3.2749e-01, 9.2836e-02, 0.0, 0.0),
    8: (23.235, 8.3204e-02, -4.582e-01, 9.2314e-01, -1.0429e+00, 7.2681e-01, -2.9618e-01, 5.4493e-02),
    9: (-2.1563, -9.3375e-02, 5.0599e-02, -3.2595e-02, 3.6349e-03, 1.7583e-02, -5.6433e-03, 0.0),
    10: (-33.966, -7.4122e-03, -4.973e-02, 3.6601e-02, -1.2392e-02, 2.3143e-03, -2.3055e-04, 9.5769e-06),
    11: (-4.2058, -5.9667e-02, 2.1085e-02, -6.0918e-03, 1.1382e-03, -1.2791e-04, 7.7661e-06, -2.0584e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-4")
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

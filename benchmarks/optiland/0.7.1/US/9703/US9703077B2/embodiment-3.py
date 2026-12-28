"""US9703077B2/embodiment-3: wide-angle lens, 5 elements, 2.9 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.9 / 2.2
HALF_FIELD = 70.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-461.325, 1.168874, (1.622769, 63.4774)),  # 1
    (4.73832, 11.7509, None),
    (6.48606, 1.392589, (1.565, 58)),
    (-7.32845, 0.0, None),
    (INF, 2.862129, None),  # 5: stop
    (-7.36883, 1.229507, (1.644774, 21.6279)),
    (5.02923, 0.274878, None),
    (8.73381, 3.467115, (1.552112, 57.7131)),
    (-2.98445, 0.05, None),
    (22.51061, 1.191578, (1.565, 58)),  # 10
    (93.14021, 0.5, None),
    (INF, 0.7, (1.517, 64.13)),
    (INF, 2.615702, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.860523, -8.56365e-04, 6.95466e-06, 1.92675e-07, -3.99809e-08),
    4: (-2.978028, 1.10979e-03, -4.75809e-06, 1.1131e-06, -9.16243e-07),
    6: (-13.511312, -2.76312e-03, 4.99809e-04, -9.45992e-05, 8.93289e-06),
    7: (0.437916, -1.36797e-02, 1.77065e-04, 2.49097e-04, -3.63432e-05),
    8: (-1.22425, -1.32437e-02, 5.77848e-04, 3.3831e-05, -4.12721e-06),
    9: (-2.105682, -7.34351e-04, -6.7579e-04, 9.35561e-05, -4.62981e-06),
    10: (-1.666697, 3.51652e-03, -1.12313e-04, 1.27819e-05, -7.18537e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9703077B2/embodiment-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

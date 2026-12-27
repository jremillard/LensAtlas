"""US8411377B2/table-16: miniature camera lens, 4 elements, 2.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.31873, 0.389, (1.535, 56.3)),  # 1
    (2.40692, 0.167, None),
    (INF, 0.182, None),  # 3: stop
    (4.545, 0.426, (1.535, 56.3)),
    (-3.2608, 0.14, None),  # 5
    (-0.85393, 0.551, (1.53, 55.8)),
    (-0.47762, 0.07, None),
    (30.2881, 0.51, (1.65, 21.4)),
    (0.86132, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.86549, 3.66915e-01, -8.15332e-01, 4.59317e+00, -1.49817e+01, 2.42373e+01, -1.75759e+01),
    2: (19.3594, -7.19486e-02, -1.24864e-01, -7.6037e+00, 2.99935e+01, -7.04185e+01, -5.08087e+01),
    4: (-1.0, -5.08257e-01, 1.16273e+00, -1.16183e+01, 2.66815e+01, -4.29398e+00, -3.62207e+02),
    5: (-10.9993, -4.82898e-01, -2.59194e-01, 1.51794e+00, 1.63996e-01, -1.50903e+01, 1.82524e+01),
    6: (-1.94279, -8.24593e-01, 3.99188e+00, -1.63905e+01, 5.26147e+01, -7.47333e+01, 3.78742e+01),
    7: (-2.77937, -9.28037e-01, 2.27822e+00, -4.1798e+00, 3.76527e+00, -1.00123e+00, 1.20351e+00),
    8: (27.9977, 4.56602e-02, -4.90615e-01, 2.52637e-01, -1.45221e-01, -6.49306e-02, 2.11778e-03),
    9: (-9.74026, -1.20888e-01, 5.25785e-02, -7.67399e-02, 4.91384e-02, -1.53454e-02, 1.79871e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-16")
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

"""US8717688B2/embodiment-4: miniature camera lens, 5 elements, 3.12 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.12 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.092, None),  # 1: stop
    (1.308, 0.503, (1.544, 55.9)),
    (91.718, 0.18, None),
    (-2.046, 0.27, (1.64, 23.3)),
    (62.469, 0.142, None),  # 5
    (2.049, 0.337, (1.544, 55.9)),
    (-97.244, 0.406, None),
    (-0.964, 0.347, (1.544, 55.9)),
    (-1.104, 0.216, None),
    (1.462, 0.542, (1.535, 56.3)),  # 10
    (0.955, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3319, 2.9657e-02, 1.8348e-01, -1.2411e+00, 2.9389e+00, -4.0864e+00, 1.3268e+00),
    3: (-1.0, -1.2376e-01, -2.7082e-01, 2.4838e-01, -1.433e+00, 2.2039e+00, -1.1185e+00),
    4: (-2.0112, 5.1148e-02, 7.4429e-02, -7.2664e-01, 9.2314e-01, 7.3527e-01, -7.7137e-01),
    5: (-81.743, -2.8471e-02, 5.6726e-01, -8.4008e-01, -3.9804e-02, 1.7698e+00, -1.236e+00),
    6: (-9.7232, -2.1412e-01, 4.35e-01, -1.6862e+00, 4.0798e+00, -7.1345e+00, 4.1876e+00),
    7: (-18.682, -8.1277e-02, -3.644e-01, 1.1896e+00, -1.8819e+00, 9.7163e-01, 5.1061e-02),
    8: (-1.4199, 9.5851e-03, -4.1453e-01, 5.23e-01, 9.5505e-01, -1.4917e+00, 5.0424e-01),
    9: (-2.7935, -3.0821e-01, 5.5005e-01, -9.776e-01, 1.3893e+00, -9.0367e-01, 2.0503e-01),
    10: (-17.262, -1.6787e-01, 2.6822e-05, 9.0769e-02, -8.8962e-02, 3.4929e-02, -4.7021e-03),
    11: (-4.9475, -1.7017e-01, 1.3083e-01, -8.3368e-02, 3.2082e-02, -7.1373e-03, 6.8712e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-4")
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

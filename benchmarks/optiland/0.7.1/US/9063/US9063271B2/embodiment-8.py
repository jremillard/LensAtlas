"""US9063271B2/embodiment-8: miniature camera lens, 6 elements, 4.89 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.89 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (1.988, 0.784, (1.535, 55.7)),
    (-12.031, 0.13, None),
    (-3.377, 0.25, (1.64, 23.3)),
    (-10.348, 0.492, None),  # 5
    (-65.745, 0.37, (1.583, 30.2)),
    (16.177, 0.354, None),
    (-2.672, 0.38, (1.64, 23.3)),
    (-4.126, 0.067, None),
    (6.488, 0.823, (1.544, 55.9)),  # 10
    (-1.796, 0.53, None),
    (-2.069, 0.4, (1.514, 56.8)),
    (4.092, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.623, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.083631, -3.7876e-03, -9.0175e-03, 1.09e-02, -2.2011e-02, 1.4399e-02, -6.1283e-03),
    3: (0.53736, -2.4175e-02, 1.6716e-02, -5.2658e-03, -4.0234e-02, 3.7227e-02, -1.1097e-02),
    4: (-24.184, -4.1191e-02, 1.2219e-01, -9.7126e-02, 1.8937e-02, 2.6001e-02, -1.0776e-02),
    5: (-7.6265, 1.7301e-02, 6.2193e-02, -5.4708e-02, 2.9173e-02, -4.6464e-03, 2.7871e-03),
    6: (-1.0, -1.75e-01, -5.8206e-04, 2.58e-02, 1.4857e-03, -2.5756e-02, 1.5373e-02),
    7: (-1.0, -9.6377e-02, -2.2663e-02, 2.5509e-02, -6.2624e-03, -6.5773e-03, 3.2612e-03),
    8: (0.67587, 1.9079e-01, -1.8315e-01, 1.3622e-01, -7.625e-02, 2.404e-02, -3.741e-03),
    9: (2.7862, 7.5666e-02, -6.5327e-02, 4.5902e-02, -2.0679e-02, 4.6229e-03, -3.5355e-04),
    10: (-1.0, -9.7422e-02, 4.7173e-02, -1.6939e-02, 3.2824e-03, -1.2549e-04, -3.3269e-05),
    11: (-2.4662, -5.4242e-03, -6.241e-04, 9.6923e-03, -4.3094e-03, 7.5895e-04, -5.2349e-05),
    12: (-5.8119, -1.9569e-02, 7.7645e-03, -9.1587e-04, 9.3096e-06, 4.7532e-06, -2.0637e-07),
    13: (-6.4677, -2.8542e-02, 4.8703e-03, -7.6847e-04, 7.5877e-05, -5.0297e-06, 1.5033e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9063271B2/embodiment-8")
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

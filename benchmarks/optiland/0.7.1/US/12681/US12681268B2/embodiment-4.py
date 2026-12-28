"""US12681268B2/embodiment-4: wide-angle lens, 6 elements, 1.948 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.948 / 2.2
HALF_FIELD = 54.735

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.312, 0.265, (1.5444, 56)),  # 1
    (-13.875, 0.155, None),
    (1.295, 0.265, (1.5876, 29)),
    (1.393, 0.286, None),
    (INF, -0.025, None),  # 5: stop
    (3.06, 0.476, (1.5444, 56)),
    (-1.913, 0.149, None),
    (6.845, 0.226, (1.661, 20.53)),
    (3.064, 0.265, None),
    (-2.176, 0.686, (1.5444, 56)),  # 10
    (-0.544, 0.04, None),
    (1.932, 0.36, (1.6153, 26)),
    (0.553, 0.592, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.444, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-40.399, 5.6902e-01, -9.7449e-01, 1.4548e+00, -1.5013e+00, 9.0401e-01, -1.2745e-01, -2.0784e-01, 1.3286e-01, -2.4412e-02),
    2: (98.984, 1.3992e+00, -4.2551e+00, 1.4109e+01, -3.9833e+01, 8.2819e+01, -1.1652e+02, 1.0323e+02, -5.2743e+01, 1.2623e+01),
    3: (-3.6672, 4.2617e-01, -2.7535e+00, 1.1322e+01, -4.6461e+01, 1.4744e+02, -3.2782e+02, 4.7132e+02, -3.806e+02, 1.2804e+02),
    4: (3.5584, -2.4014e-01, -1.7216e-01, -1.2878e+01, 2.0438e+02, -1.7698e+03, 9.0087e+03, -2.6957e+04, 4.3955e+04, -3.0193e+04),
    6: (0.50334, -7.4973e-03, 1.3473e-02, -1.3802e+00, 1.1067e+01, -8.8188e+01, 6.0815e+02, -2.7728e+03, 6.7355e+03, -6.5804e+03),
    7: (1.1748, -4.3216e-01, 1.1019e+00, -8.5763e+00, 5.1299e+01, -1.9154e+02, 3.6065e+02, -1.2724e+02, -6.0535e+02, 6.8369e+02),
    8: (44.318, -7.463e-01, 1.4008e+00, -7.5968e+00, 3.1433e+01, -6.4749e+01, 1.629e+00, 2.6451e+02, -4.7715e+02, 2.7556e+02),
    9: (-2.2202, -3.7914e-01, 7.5313e-01, -2.6044e+00, 8.8301e+00, -1.8739e+01, 2.2104e+01, -1.2122e+01, 5.5756e-01, 1.4592e+00),
    10: (-0.37971, 1.4964e-02, 3.2042e-01, -1.3646e+00, 3.9161e+00, -5.476e+00, 3.2522e+00, -9.5578e-02, -6.1462e-01, 1.283e-01),
    11: (-1.1832, 1.3663e+00, -5.7413e+00, 1.7048e+01, -3.4735e+01, 4.7147e+01, -4.1057e+01, 2.1982e+01, -6.6126e+00, 8.5958e-01),
    12: (-3.6955, -1.2889e-01, -1.0207e-01, 3.5348e-01, -4.6962e-01, 3.673e-01, -1.768e-01, 5.1306e-02, -8.2256e-03, 5.5917e-04),
    13: (-5.2245, -7.22e-02, -2.8408e-03, 4.1447e-02, -4.3219e-02, 2.4196e-02, -8.0976e-03, 1.6058e-03, -1.7362e-04, 7.8762e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681268B2/embodiment-4")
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

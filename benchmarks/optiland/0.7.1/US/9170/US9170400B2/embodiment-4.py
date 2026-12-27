"""US9170400B2/embodiment-4: miniature camera lens, 6 elements, 5.77 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.77 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.237, None),  # 1: stop
    (2.99, 0.593, (1.535, 55.7)),
    (25.799, 0.577, None),
    (10.916, 0.451, (1.64, 23.3)),
    (3.202, 0.424, None),  # 5
    (5.78, 1.323, (1.544, 55.9)),
    (-13.455, 0.385, None),
    (-14.72, 0.981, (1.544, 55.9)),
    (-1.622, 0.252, None),
    (-1.424, 0.509, (1.544, 55.9)),  # 10
    (-1.632, 0.165, None),
    (242.528, 0.534, (1.535, 55.7)),
    (1.497, 0.7, None),
    (INF, 0.37, (1.517, 64.2)),
    (INF, 0.539, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.2294, -2.0424e-03, 4.4841e-04, -3.4075e-04, -1.3568e-04, 2.4605e-04, -1.3625e-04),
    3: (-1.0, -1.1488e-03, 1.175e-03, -8.4452e-06, -1.0523e-03, 6.8866e-04, -2.6974e-04),
    4: (3.0, -5.1594e-02, 9.8404e-03, -4.59e-03, 4.0722e-04, 2.9488e-04, -2.1129e-04),
    5: (-11.621, -6.9409e-03, -2.5185e-03, 9.0462e-04, -2.2545e-04, -1.6309e-05, 8.5804e-06),
    6: (-20.0, 8.7555e-03, -2.4006e-03, 5.5049e-04, -3.1963e-04, 5.497e-05, -3.3301e-06),
    7: (-5.6794, -1.7746e-02, -3.5093e-03, 3.8098e-04, -1.949e-05, -5.9731e-07, 0.0),
    8: (-2.5583, -2.0012e-02, -1.7833e-03, -8.8439e-04, 4.9856e-04, -5.6334e-05, -5.2508e-07),
    9: (-2.9292, 9.5482e-03, 1.433e-03, 1.3061e-04, -4.7334e-06, -8.1344e-06, 0.0),
    10: (-3.441, 2.1019e-02, 2.465e-04, -1.0269e-03, 8.6507e-05, 1.7154e-05, -2.5872e-06),
    11: (-6.6678, -1.5556e-02, 2.5031e-03, -9.6985e-04, 1.7164e-04, -6.4986e-07, -7.9289e-07),
    12: (-1.0, -5.2359e-02, 1.6554e-03, 8.3551e-04, -4.4167e-05, -4.8897e-06, 3.8641e-07),
    13: (-5.9588, -2.1721e-02, 2.9792e-03, -2.7013e-04, 1.4044e-05, -4.4447e-07, 5.2524e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9170400B2/embodiment-4")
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

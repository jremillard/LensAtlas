"""US9523841B1/embodiment-11: miniature camera lens, 8 elements, 6.41 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.41 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.456, None),  # 1: stop
    (3.064, 0.633, (1.544, 55.9)),
    (4.147, 0.176, None),
    (5.668, 0.652, (1.544, 55.9)),
    (-143.351, 0.05, None),  # 5
    (6.037, 0.35, (1.66, 20.3)),
    (3.899, 0.633, None),
    (26.729, 0.752, (1.544, 55.9)),
    (-9.478, 0.148, None),
    (-6.084, 0.5, (1.66, 20.3)),  # 10
    (-118.455, 0.275, None),
    (5.852, 0.753, (1.544, 55.9)),
    (22.628, 0.148, None),
    (4.014, 0.6, (1.66, 20.3)),
    (5.356, 0.782, None),  # 15
    (3.284, 0.75, (1.632, 23.4)),
    (1.87, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.596, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.8187, -2.9022e-04, 3.3745e-03, -4.4509e-03, 3.2471e-03, -1.337e-03, 2.8507e-04, -2.4708e-05),
    3: (-3.4704, -5.7097e-03, -6.6698e-03, 5.8047e-03, -4.5722e-03, 2.159e-03, -5.3559e-04, 5.6847e-05),
    4: (0.66794, -1.6616e-02, -2.8175e-03, -4.3049e-05, -2.389e-04, 5.3485e-04, -2.0655e-04, 2.7164e-05),
    5: (-1.0, -9.4157e-03, 7.1783e-04, -4.2134e-04, 1.5548e-04, -3.5506e-05, -3.0015e-06, 3.3368e-07),
    6: (-11.173, -7.7028e-03, 3.4461e-03, -1.4246e-03, 1.4459e-05, 1.2369e-05, 4.366e-07, 4.8966e-07),
    7: (-5.3583, -1.7777e-04, 1.9724e-03, -9.8895e-04, 1.1766e-04, -1.8125e-06, 2.5777e-06, 1.3015e-08),
    8: (-11.423, -3.1141e-03, -3.0832e-03, -3.8056e-04, 9.4417e-04, -4.7063e-04, 8.8687e-05, -5.1551e-06),
    9: (-1.0, -4.2187e-03, -6.8689e-04, -5.5245e-04, 9.645e-05, 3.208e-05, -1.6714e-05, 2.1223e-06),
    10: (-38.457, -4.9834e-02, 3.3078e-02, -1.3389e-02, 3.4395e-03, -5.1114e-04, 4.0067e-05, -1.2929e-06),
    11: (-14.25, -5.3348e-02, 2.7876e-02, -9.2428e-03, 1.9058e-03, -2.2204e-04, 1.34e-05, -3.2827e-07),
    12: (1.5358, -5.3635e-03, 1.3915e-03, -8.8019e-04, 1.7318e-04, -2.2562e-05, 1.7043e-06, -5.1067e-08),
    13: (-1.0, 3.1933e-02, -1.1407e-02, 2.3271e-03, -3.3395e-04, 2.9562e-05, -1.4356e-06, 2.921e-08),
    14: (-0.01053, -8.8391e-03, 7.1645e-05, -2.6111e-04, 2.0557e-05, 4.5655e-07, -8.8556e-08, 2.2376e-09),
    15: (-20.0, -2.7957e-04, 1.2134e-03, -6.5498e-04, 8.8315e-05, -5.3096e-06, 1.5184e-07, -1.6863e-09),
    16: (-17.235, -3.3694e-02, 2.7384e-03, -2.446e-05, -6.664e-06, 3.5997e-07, -7.381e-09, 5.2723e-11),
    17: (-5.9691, -1.9362e-02, 2.6056e-03, -2.8118e-04, 2.0114e-05, -8.6194e-07, 1.9839e-08, -1.8743e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-11")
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

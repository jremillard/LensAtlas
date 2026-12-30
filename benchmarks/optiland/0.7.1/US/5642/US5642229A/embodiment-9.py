"""Projection lens for a television tube, 135.2 mm, F/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2879.142  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-10.3063, -1.017e-07, 2.112e-11, -1.939e-15, 5.057e-20),
    4: (4.0175, -1.052e-07, 4.329e-11, -3.533e-15, 4.099e-19),
    7: (7.2167, -2.099e-07, 1.552e-11, -1.124e-14, 1.593e-18),
    8: (26.5034, -3.064e-07, 1.732e-11, 1.043e-16, 1.015e-18),
    9: (-4.8797, -7.497e-07, -8.052e-11, -1.312e-13, 2.454e-17),
    10: (-30.0, -5.194e-07, -1.899e-10, -8.096e-14, 1.594e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (153.137, 11.977, 1.5891),  # 1
    (271.368, 4.341, None),
    (234.507, 8.826, 1.492),
    (190.735, 49.225, None),
    (131.617, 26.2, 1.5891),  # 5
    (-250.442, 15.0, None),
    (-515.411, 10.256, 1.492),
    (-353.257, 35.638, None),
    (182.555, 9.988, 1.492),
    (812.097, 29.549, None),  # 10
    (-63.591, 3.0, 1.62),
    (INF, 11.0, 1.3997),
    (INF, 11.0, 1.5374),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f0_over_f1"] = None  # this program cannot calculate it
out["f2_over_f45"] = None  # this program cannot calculate it
print(json.dumps(out))

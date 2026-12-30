"""Projection television lens corrected for color, with 6 lenses, f = 121.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.63e-07, -3.62e-12, 1.01e-15, 5.31e-19, -6.83e-23, -1.07e-26),
    4: (0.0, 1.09e-07, 7.64e-12, -2.9e-15, 4.21e-19, -9.56e-23, 8.46e-27),
    9: (0.0, -7.45e-08, -4.57e-11, 5.67e-15, -1.3e-18, 1.87e-23, 3.53e-26),
    11: (0.0, -1.44e-06, 8.92e-10, -4.66e-13, 6.55e-17, 4.01e-20, -1.36e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-298.382, 8.0, 1.491),  # 1
    (-391.052, 74.412, None),
    (124.451, 25.2, 1.491),
    (-322.658, 0.2, None),
    (399.811, 5.644, 1.717),  # 5
    (119.318, 0.25, None),
    (82.054, 33.7, 1.517),
    (-254.331, 0.258, None),
    (-770.913, 8.0, 1.491),
    (-433.056, 69.054, None),  # 10
    (-55.67, 2.352, 1.491),
    (INF, 11.88343, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-8")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

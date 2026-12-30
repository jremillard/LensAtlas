"""Camera lens, 5 elements, 9.1 mm, f/4.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001815, 3.351e-06, -5.326e-08, 1.53e-09),
    3: (0.0, -0.000564, -5.567e-05, 2.694e-06, 6.969e-10),
    9: (0.0, -0.001688, 1.495e-05, -2.485e-06, -7.742e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.94, 2.76, 1.5114),  # 1
    (4.3, 6.56, None),
    (3.911, 2.54, 1.5114),
    (3.903, 0.86, None),
    (INF, 1.87, None),  # 5
    (7.059, 3.42, 1.77621),
    (-6.395, 0.65, 1.81263),
    (36.339, 1.0, None),
    (7.925, 1.5, 1.5114),
    (18.83, 7.86, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6825993B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))

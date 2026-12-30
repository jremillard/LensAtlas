"""Camera lens, 3 elements, 25.59 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.265375, 1.38363e-05, 1.34404e-06, -8.46045e-09),
    3: (-23.3716, -0.000415426, 2.54099e-05, -5.72069e-07),
    5: (-9.96968, 0.00361975, -9.53691e-05, -8.07929e-06),
    6: (-0.0064442, -0.000693889, 0.00098659, -0.000288852),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.924, 4.8, 1.492),  # 1
    (41.951, 1.4, None),
    (-34.839, 0.91, 1.583),
    (4.901, 1.0, None),
    (7.659, 1.8, 1.492),  # 5
    (-14.422, 16.972536, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5701207A/example-18")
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

"""Camera lens, 4 elements, 6.56 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-5.1004, -0.0074637, 0.018371, -0.0038733, -0.00074236, -0.00061612, 0.0004452, -5.2655e-05, -5.8732e-06),
    8: (-2.8176024, -0.009873, 0.017177, -0.0030717, -0.0017903, -0.00090337, 0.0010817, -0.00029701, 2.5117e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.8515, 1.7, 1.84666),  # 1
    (-13.8515, 1.3, None),
    (-3.2957, 0.6, 1.92286),
    (11.2147, 0.03, None),
    (13.3788, 3.8, 1.816),  # 5
    (-3.8042, 0.25, None),
    (3.85, 1.5, 1.4902),
    (4.25, 4.4, None),
    (INF, 1.3, 1.5168),
    (INF, 0.002508, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747810B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

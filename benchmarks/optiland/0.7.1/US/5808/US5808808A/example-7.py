"""Wide-angle lens, 4 elements, 16 mm, f/3.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.2312e-05, -1.5072e-07, 2.4601e-11, 3.1847e-13),
    2: (0.0, 6.8036e-05, 4.2836e-08, 3.6268e-09, -1.8914e-11),
    6: (0.0, 0.00013775, -1.3791e-06, 8.6193e-08, -2.0787e-09),
    8: (0.0, 5.5436e-05, 3.045e-07, -5.4491e-09, 4.7004e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.1706, 2.323, 1.48749),  # 1
    (10.6939, 23.441, None),
    (INF, 0.9, None),
    (10.7198, 3.615, 1.80518),
    (6.1085, 5.799, 1.6516),  # 5
    (-45.1276, 9.973, None),
    (-7.7057, 2.0, 1.497),
    (-13.4686, 7.018967, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-7")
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

"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.002945, -7.9687e-06, 1.93752e-08, -1.81827e-09, 5.095e-11),
    7: (-0.007394, 3.0204e-06, -1.87387e-08, 7.64002e-10, 2.8663e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.67, 6.848, 1.816),  # 1
    (138.378, 2.054, 1.83195),
    (37.237, 0.1, None),
    (13.726, 2.643, 1.847),
    (10.061, 10.093, None),  # 5
    (-10.03, 2.183, 1.847),
    (-13.597, 0.1, None),
    (-92.487, 2.408, 1.81605),
    (118.396, 5.68, 1.8224),
    (-20.381, 29.167, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.006876525, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-72")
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

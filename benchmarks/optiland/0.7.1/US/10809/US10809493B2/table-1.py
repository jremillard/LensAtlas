"""Wide-angle lens, 5 elements, 5.06 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.74, -0.002233, -0.0001216, 2.454e-06, 2.981e-07, -1.416e-08, 1.881e-10),
    2: (-1.24, -0.000986, -0.0009995, 0.0001776, -1.276e-05, 4.989e-07, -6.325e-09),
    3: (1.68, -0.0001842, -3.919e-05, 6.007e-06, -6.635e-08, -9.174e-09, 0.0),
    4: (0.0, 0.0004887, -4.924e-05, 1.405e-05, -4.672e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.323, 2.905, 1.775),  # 1
    (2.01, 4.415, None),
    (8.905, 4.328, 1.814),
    (-10.547, 0.961, None),
    (INF, 0.1, None),  # 5
    (7.473, 1.735, 1.5),
    (-5.415, 0.178, None),
    (-5.589, 0.6, 1.968),
    (-24.67, 2.944, None),
    (6.058, 1.537, 1.892),  # 10
    (10.063, 2.296, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10809493B2/table-1")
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

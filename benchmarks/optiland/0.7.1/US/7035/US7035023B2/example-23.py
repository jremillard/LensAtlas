"""Miniature camera lens, 4 elements, 4.078 mm, f/4.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-12.3624, 0.0, -0.130462, 0.11607, -0.261064),
    3: (-0.366568, -0.121079, -0.0280057, 0.0928937, -0.0880623),
    4: (-2.20647, -0.314623, 0.469745, -0.0955122, -0.0782209),
    5: (1.68609, -0.0342262, 0.10881, -0.0105214, 0.00172397),
    6: (-10.6364, -0.0261412, 0.00433284, -0.0113261, 0.00412931),
    7: (0.541556, 0.052564, -0.0204724, 0.00240962, -0.000246846),
    8: (-0.703483, 0.0352387, 0.0208498, -0.00608099, 0.000340941),
    9: (-0.868417, 0.00587767, 0.00483556, -0.0010473, 5.4789e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (2.996, 1.0, 1.5247),
    (-1.641, 0.44, None),
    (-0.677, 0.7, 1.58306),
    (-2.506, 0.1, None),  # 5
    (1.882, 1.26, 1.5247),
    (-3.332, 0.48, None),
    (-1.354, 0.72, 1.58306),
    (-2.31, 1.22, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-23")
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

"""Wide-angle lens, 6 elements, 4.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-94.1537, -0.0043543, 0.00073847, -6.3839e-05, 3.1021e-06, -6.3632e-08),
    2: (-4.0044, 0.0031143, -0.00045045, 0.00024379, -3.7692e-05, 2.4259e-06),
    3: (-1.5832, -0.0042953, -6.6743e-05, -3.7501e-05, 6.3967e-06, -5.2183e-07),
    4: (0.2833, 0.00024162, 2.4097e-05, -1.184e-06, 1.9074e-07, -4.0434e-09),
    11: (44.4138, -0.0016085, -8.8171e-05, 2.4434e-06, -2.761e-07, 1.3881e-09),
    12: (66.7133, -0.0023145, -0.00028587, 1.0778e-05, 1.5796e-07, -1.3515e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.6418, 0.636, 1.586),  # 1
    (4.0791, 2.1941, None),
    (-6.412, 4.9752, 1.586),
    (-5.2043, -0.9589, None),
    (INF, 1.0388, None),  # 5
    (12.5915, 4.6803, 1.497),
    (-12.591, 2.5505, None),
    (9.4985, 1.2055, 1.923),
    (4.9207, 4.4279, 1.497),
    (-8.849, 0.6054, None),  # 10
    (28.3542, 2.7417, 1.586),
    (25.8789, 0.2397, None),
    (INF, 0.55, 1.517),
    (INF, 0.2397, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 1.0291, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11442251B2/example-2")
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

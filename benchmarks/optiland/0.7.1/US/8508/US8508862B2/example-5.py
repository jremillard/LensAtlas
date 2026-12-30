"""Camera lens, 4 elements, 4.45 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (1.649144471, -0.004652144836, 0.009895083359, -0.02276779822, 0.009953513298, 0.008074522583, -0.01171582453, 0.005106903139, -0.0008141031646),
    9: (18.83468751, -0.001919688115, 0.003321459082, 0.01305029618, -0.0168946153, 0.008162432445, -0.0001049080871, -0.001050520151, 0.000218955607),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-19.8809, 0.9, 1.48749),  # 1
    (4.0158, 4.939, None),
    (INF, 0.202, None),
    (4.5092, 2.914, 1.883),
    (-26.1775, 0.567, None),  # 5
    (-8.7832, 0.7, 1.92286),
    (5.9625, 0.204, None),
    (4.0404, 2.0, 1.80348),
    (-16.464, 4.193, None),
    (INF, 0.4, 1.5168),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))

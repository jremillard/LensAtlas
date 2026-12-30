"""Camera lens, 6 elements, 20.01 mm, f/2.43. Optiland 0.7.1.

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
    1: (0.0, -6.73538e-05, -3.07899e-07, -1.81784e-09, 6.98371e-11),
    10: (0.0, 5.50839e-05, 8.64191e-08, 3.64358e-10, 6.27272e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-19.041, 1.0, 1.68893),  # 1
    (35.375, 0.1, None),
    (18.449, 1.99, 1.883),
    (-21.673, 0.8, None),
    (INF, 6.17, None),  # 5
    (-7.627, 1.08, 1.84666),
    (-40.431, 2.88, 1.83481),
    (-12.603, 0.1, None),
    (84.682, 4.43, 1.8061),
    (-15.269, 8.58, None),  # 10
    (-19.987, 1.2, 1.84666),
    (-104.398, 4.672, None),
    (INF, 1.3, 1.5168),
    (INF, 0.499676, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9086525B2/embodiment-5")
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

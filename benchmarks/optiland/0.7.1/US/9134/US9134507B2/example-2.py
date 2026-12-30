"""Camera lens, 6 elements, 18.34 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.79018, 0.000147147, -1.66166e-06, 1.5922e-07, -3.48523e-09),
    12: (-2.38795, 0.000175179, 4.15425e-06, 1.26254e-07, -7.3691e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-36.757, 0.8, 1.48749),  # 1
    (14.461, 1.79, None),
    (-19.505, 0.8, 1.84666),
    (-45.354, 0.2, None),
    (16.326, 2.54, 1.7725),  # 5
    (-22.028, 1.52, None),
    (INF, 1.0, None),
    (13.757, 2.89, 1.83481),
    (-8.979, 1.65, 1.68893),
    (13.233, 1.86, None),  # 10
    (-12.445, 1.2, 1.83441),
    (-13.926, 12.441, None),
    (INF, 1.4, 1.5168),
    (INF, 0.499909, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134507B2/example-2")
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

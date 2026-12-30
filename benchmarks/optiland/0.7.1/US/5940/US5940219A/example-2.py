"""Camera lens, 3 elements, 5.41 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.002622199, -1.17223e-05, -2.432723e-09, -1.155888e-11),
    2: (0.0, -0.001710719, 5.536147e-06, -1.319e-09, -1.157214e-11),
    3: (0.0, 0.002069173, -4.753103e-06, -2.136551e-09, -1.162078e-11),
    4: (0.0, 0.007432929, -9.71479e-06, -1.018238e-09, -1.155505e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.4533, 0.8, 1.49018),  # 1
    (3.5023, 1.23, None),
    (-2.2603, 1.58, 1.49018),
    (-2.2727, 0.2, None),
    (3.531, 2.94, 1.7433),  # 5
    (4.5618, 3.344178, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940219A/example-2")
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

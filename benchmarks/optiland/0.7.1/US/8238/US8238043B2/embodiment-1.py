"""Camera lens, 4 elements, 6.41 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.006477, -0.0006558, -0.0004552, 0.000166, -3.695e-05),
    8: (0.23, 0.001247, -1.264e-05, -1.282e-05, 3.513e-06, -4.279e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.04, 1.6, 1.923),  # 1
    (1.83, 1.82, None),
    (INF, 0.1, None),
    (7.29, 1.8, 1.835),
    (-2.06, 0.5, 1.699),  # 5
    (9.73, 0.68, None),
    (-12.48, 2.26, 1.694),
    (-3.33, 4.93, None),
    (INF, 0.8, 1.517),
    (INF, -0.033868, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238043B2/embodiment-1")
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

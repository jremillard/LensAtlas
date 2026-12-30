"""Camera lens, 6 elements, 26.4 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -3.9017e-05, -2.6584e-07, 0.0, 0.0, 0.0),
    11: (-0.11539, 4.1275e-05, 1.1468e-07, -1.0716e-08, 1.4729e-10, -8.4211e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.574, 1.85, 1.883),  # 1
    (43.982, 0.92, None),
    (-31.152, 0.8, 1.72825),
    (22.142, 0.63, None),
    (INF, 3.48, None),  # 5
    (26.039, 2.21, 1.883),
    (-26.039, 3.63, None),
    (-13.631, 0.8, 1.7847),
    (-99.156, 1.5, None),
    (87.034, 3.5, 1.8514),  # 10
    (-13.649, 2.56, None),
    (-16.487, 1.0, 1.6727),
    (77.8469, 11.81, None),
    (INF, 1.3, 1.5168),
    (INF, 0.463827, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-7")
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

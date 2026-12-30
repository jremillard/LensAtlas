"""Small fisheye lens, 5 elements, 0.68 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.034  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.2373, 0.009468, -4.193e-05, -2.262e-06),
    4: (2.1156, 0.02767, 0.004818, -0.000172),
    6: (-0.5661, -0.004924, -0.01366, -0.01204),
    7: (0.2531, 0.0405, -0.008343, -0.02707),
    10: (-1.1197, -0.07753, 0.01231, 0.3965),
    11: (-2.0218, -0.02403, 0.0587, 0.2138),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.469, 0.6, 1.5251),  # 1
    (4.605, 1.934, None),
    (-12.3, 0.573, 1.5251),
    (4.642, 0.533, None),
    (-5.585, 0.7, 1.5251),  # 5
    (1.539, 0.182, None),
    (1.547, 2.673, 1.6073),
    (2.794, 0.05, None),
    (INF, 0.05, None),
    (0.952, 2.293, 1.5251),  # 10
    (-0.693, 0.4, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-7")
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

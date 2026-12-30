"""Small fisheye lens, 5 elements, 0.49 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.8611, 0.006034, -2.982e-05, -4.066e-06),
    4: (0.0655, 0.009444, 0.0002192, 0.0002688),
    6: (-0.289, 0.004438, -0.005356, -0.001505),
    7: (0.8734, 0.01268, 0.002411, -0.001368),
    10: (-1.0831, -0.01021, 0.207, -0.7261),
    11: (-2.4427, 0.1265, 0.3396, 0.1159),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.977, 0.7, 1.5251),  # 1
    (3.497, 2.706, None),
    (-381.03, 0.5, 1.5251),
    (2.676, 1.0, None),
    (239.374, 0.6, 1.5251),  # 5
    (1.466, 0.425, None),
    (2.431, 4.428, 1.6073),
    (7.565, 0.05, None),
    (INF, 0.05, None),
    (0.985, 1.71, 1.5251),  # 10
    (-1.365, 0.623, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-11")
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

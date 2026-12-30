"""Small fisheye lens, 6 elements, 0.8 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.05e-07, 7.816e-08, 3.559e-09, -1.64e-12),
    4: (-0.7555, 0.001292, 4.341e-05, 7.132e-06, -9.406e-07),
    5: (0.0, -9.344e-06, -1.547e-06, -9.425e-08, -2.194e-08),
    6: (-1.4233, -0.002058, 0.0005929, 3.718e-05, -2.401e-06),
    11: (1.4511, -0.07684, 0.03978, -0.04413, 0.0),
    12: (-0.7698, 0.03193, 0.003816, -0.001947, 0.00228),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.029, 1.2, 1.6968),  # 1
    (10.081, 4.906, None),
    (86.782, 0.95, 1.5251),
    (4.296, 2.724, None),
    (-11.332, 0.85, 1.5251),  # 5
    (1.983, 0.727, None),
    (4.036, 4.177, 1.8467),
    (-27.917, 1.652, None),
    (INF, 0.7, 1.8467),
    (4.556, 0.1, None),  # 10
    (1.891, 2.983, 1.5917),
    (-1.669, 0.815, None),
    (INF, 0.5, 1.5163),
    (INF, 1.03, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-13")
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

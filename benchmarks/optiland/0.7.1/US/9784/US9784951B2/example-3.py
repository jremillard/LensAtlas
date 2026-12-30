"""Projection lens, 20 elements, 8.794 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.0288e-06, -4.8136e-10, 1.0203e-11, -1.2931e-14, 1.602e-17),
    3: (0.0, 2.7333e-05, -3.8931e-08, 3.0928e-11, 4.901e-14, -7.9231e-17),
    4: (-0.73246, 9.8048e-06, 1.5646e-07, -1.3118e-09, 1.4005e-12, 2.2631e-17),
    36: (0.0, -4.7344e-06, -3.765e-10, -6.809e-12, 1.0441e-14, -1.2792e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (45.972, 4.0, 1.812),  # 1
    (29.724, 6.0, None),
    (43.878, 3.5, 1.518),
    (11.246, 29.77, None),
    (-105.952, 2.0, 1.854),  # 5
    (25.424, 3.46, 1.597),
    (-16.525, 0.91, None),
    (-12.828, 2.0, 1.854),
    (54.446, 6.74, 1.597),
    (-16.459, 0.67, None),  # 10
    (101.319, 9.2, 1.44),
    (-24.889, 25.42, None),
    (95.263, 6.26, 1.816),
    (-115.913, 0.5, None),
    (27.076, 7.74, 1.812),  # 15
    (44.805, 20.83, None),
    (-37.907, 1.5, 1.591),
    (52.144, 26.73, None),
    (-135.773, 2.0, 1.658),
    (93.142, 2.48, None),  # 20
    (-174.924, 5.27, 1.854),
    (-39.13, 0.5, None),
    (43.367, 6.02, 1.856),
    (-349.973, 24.49, None),
    (INF, 13.85, None),  # 25
    (-27.767, 2.0, 1.768),
    (66.244, 4.06, 1.597),
    (-31.732, 3.94, None),
    (-19.383, 1.5, 1.725),
    (95.059, 6.37, 1.597),  # 30
    (-30.892, 0.5, None),
    (-85.334, 3.54, 1.597),
    (-46.532, 0.5, None),
    (67.107, 9.34, 1.597),
    (-42.842, 0.5, None),  # 35
    (INF, 3.4, 1.585),
    (-112.4, 2.5, None),
    (INF, 32.0, 1.518),
    (INF, 2.0, None),
    (INF, 18.0, 1.812),  # 40
    (INF, 13.46, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9784951B2/example-3")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))

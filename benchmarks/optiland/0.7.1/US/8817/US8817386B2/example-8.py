"""Miniature camera lens, 4 elements, 3.66 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-4.55907, 0.289161, -0.182554, 0.00586643, 0.469049, -0.255303, -2.07177, 2.28039),
    3: (-1.0, -0.0685562, 0.0401202, -0.402202, 1.43853, -2.68521, 0.0405563, 2.52437),
    4: (-1.0, -0.0401524, 0.0591822, 0.681259, -3.39246, 8.84128, -13.3944, 9.103),
    5: (-10.0, 0.0838326, 0.146912, -0.0377038, 1.42766, -5.45341, 8.53601, -3.94755),
    6: (-0.336938, -0.258709, 0.049162, -0.311022, 0.110153, -0.216266, 0.88375, -1.51003),
    7: (-0.380114, -0.227432, 0.282613, -0.523115, 0.584786, -0.30535, 0.000913509, 0.0485489),
    8: (-8.60869, -0.141133, 0.0351392, 0.00734396, -0.00615495, 0.00123228, -7.66144e-05, 0.0),
    9: (-3.78246, -0.125182, 0.0654399, -0.0255046, 0.0063321, -0.000902223, 5.40134e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.163, None),  # 1
    (1.26157, 0.417, 1.566),
    (7.1249, 0.146, None),
    (-81.3008, 0.242, 1.65),
    (4.3329, 0.462, None),  # 5
    (-1.80999, 0.554, 1.544),
    (-1.73979, 0.809, None),
    (1.76225, 0.67, 1.535),
    (1.20898, 0.5, None),
    (INF, 0.3, 1.516),  # 10
    (INF, 0.23, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/example-8")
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

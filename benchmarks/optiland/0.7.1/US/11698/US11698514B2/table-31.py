"""Miniature camera lens, 6 elements, 5.99 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3036, 0.01067, -0.018313, 0.061371, -0.094368, 0.081675, -0.033965, 0.001304, 0.0039046, -0.0009946),
    2: (26.3829, -0.013915, 0.14631, -0.34414, 0.58273, -0.70391, 0.56469, -0.28189, 0.078318, -0.0091421),
    3: (-36.0804, -0.11458, 0.40186, -0.82412, 1.2883, -1.5234, 1.2778, -0.69839, 0.21969, -0.029794),
    4: (-70.3753, 0.021342, 0.086659, -0.42165, 1.409, -3.1561, 4.3999, -3.6705, 1.6771, -0.32362),
    5: (-10.786, -0.064833, -0.32556, 3.1387, -16.588, 49.346, -91.412, 103.08, -64.687, 17.293),
    6: (-86.042, -0.49545, 2.4946, -7.3295, 13.652, -16.156, 11.866, -5.7961, 2.2251, -0.54199),
    7: (-68.3678, -0.41243, 1.3849, -2.2532, -1.8697, 18.17, -38.496, 40.066, -21.331, 4.6819),
    8: (-19.1354, -0.27509, 0.62655, -1.2839, 2.4907, -3.4035, 3.2992, -2.2755, 0.97727, -0.18751),
    9: (0.0, -0.0082191, -0.0271, 0.065198, -0.12423, 0.17462, -0.13634, 0.057654, -0.01252, 0.0010994),
    10: (0.0, -0.0039498, 0.0078295, -0.03542, 0.039766, -0.025125, 0.010991, -0.0034307, 0.00065097, -5.3346e-05),
    11: (18.1038, -0.040874, 0.037101, -0.014797, -0.0015647, 0.003739, -0.0015004, 0.00029185, -2.8615e-05, 1.1312e-06),
    12: (0.0, -0.077477, 0.048171, -0.032081, 0.018714, -0.0087712, 0.0028433, -0.00057938, 6.6241e-05, -3.1889e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5205, 1.1614, 1.55),  # 1
    (-12.7212, 0.131, None),
    (-9.5843, 0.24, 1.67),
    (3.8364, 0.6068, None),
    (-5.7528, 0.2568, 1.67),  # 5
    (-2.817, 0.0383, None),
    (-7.4557, 0.24, 1.55),
    (4.0493, 0.606, None),
    (-8.0478, 0.2951, 1.55),
    (21.5088, 0.4604, None),  # 10
    (-20.0, 0.6987, 1.64),
    (-18.0, 0.0569, None),
    (INF, 0.11, 1.52),
    (INF, 0.5387, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11698514B2/table-31")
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

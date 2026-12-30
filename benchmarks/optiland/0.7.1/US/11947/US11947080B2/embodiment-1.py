"""Miniature camera lens, 7 elements, 6.229 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.32069, -0.0053856, 0.0074526, -0.0083484, 0.0056372, -0.0024131, 0.0006493, -0.00010636, 9.6314e-06, -3.705e-07),
    2: (-21.568, -0.0042538, -0.0035198, 0.0080859, -0.0070084, 0.0035737, -0.0011284, 0.00021529, -2.2657e-05, 1.006e-06),
    3: (8.2328, -0.019738, 0.0059977, -0.0028402, 0.0018138, -0.00072997, 0.00014653, -9.5976e-06, -7.9718e-07, 9.4906e-08),
    4: (6.4203, -0.0091341, -0.0052361, 0.015257, -0.016918, 0.011409, -0.0048325, 0.0012426, -0.00017637, 1.0539e-05),
    5: (-156.59, -0.028237, 0.019952, -0.03352, 0.032206, -0.020078, 0.0080033, -0.0019585, 0.00026868, -1.5859e-05),
    6: (-167.4, -0.019607, 0.017857, -0.02587, 0.01462, -0.0033163, -0.00021737, 0.00027482, -5.2995e-05, 3.4336e-06),
    7: (95.353, -0.029177, 0.042237, -0.054612, 0.040563, -0.018277, 0.0051512, -0.00089371, 8.7948e-05, -3.7804e-06),
    8: (-95.888, -0.021866, 0.014285, -0.016528, 0.011901, -0.005312, 0.00148, -0.00025062, 2.3464e-05, -9.1902e-07),
    9: (-65.314, -0.0046896, 0.0078986, -0.007864, 0.0032654, -0.00066213, 1.8237e-05, 1.8143e-05, -3.2561e-06, 1.7851e-07),
    10: (-25.297, -0.035796, 0.02054, -0.0091187, 0.0026318, -0.00051711, 6.8105e-05, -5.7568e-06, 2.8064e-07, -5.8948e-09),
    11: (-7.1981, -0.02054, 0.013647, -0.0087688, 0.0031603, -0.00074231, 0.00011178, -1.0296e-05, 5.2386e-07, -1.1152e-08),
    12: (-78.815, 0.015136, -0.0073802, 0.0010847, -8.9535e-05, 1.1983e-06, 3.5527e-07, -7.4016e-09, -1.4167e-09, 5.6098e-11),
    13: (1.7919, -0.046579, 0.011205, -0.001816, 0.00021977, -1.8017e-05, 9.5313e-07, -3.1176e-08, 5.7509e-10, -4.5875e-12),
    14: (-21.033, -0.017226, 0.002079, -6.0206e-05, -2.4332e-05, 3.8778e-06, -2.7379e-07, 1.0413e-08, -2.0589e-10, 1.6563e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.95, 1.031, 1.5806),  # 1
    (8.482, 0.143, None),
    (6.624, 0.349, 1.67),
    (5.406, 0.875, None),
    (35.203, 0.175, 1.67),  # 5
    (11.72, 0.031, None),
    (21.776, 0.735, 1.5444),
    (-25.479, 0.503, None),
    (6.937, 0.509, 1.64),
    (3.436, 0.236, None),  # 10
    (2.0, 0.649, 1.5444),
    (6.05, 1.143, None),
    (-8.838, 0.659, 1.5444),
    (5.762, 0.453, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.13, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11947080B2/embodiment-1")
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

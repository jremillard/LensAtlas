"""Miniature camera lens, 5 elements, 3.95 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8
    2: (-0.22304502, -0.029551077, 0.10309419, -0.65677972, 1.0258594, -0.65801447),
    3: (-0.30057762, -0.012440554, -0.15518575, -0.16129845, 0.36931689, -0.19957325),
    4: (12.233602, -0.023948928, 1.1180756, -2.8767166, 2.7663494, -0.85856217),
    5: (-11.000009, 0.19247044, 0.17546528, -0.44298715, 0.17977885, 0.093567029),
    6: (-2.0940725, 0.084326317, -0.31517586, 0.5520098, -0.20309132, -0.046908247),
    7: (-5.455796, -0.7519015, 1.3976994, -1.3659622, 0.94719883, -0.29921746),
    8: (0.0, 0.29381315, -0.73617988, 0.6938294, -0.29055421, 0.039192512),
    9: (-2.3081527, -0.18579859, -0.0090922748, 0.21025333, -0.14007642, 0.027002884),
    10: (-10.9845752, -0.0069022574, -0.01140698, 0.016879426, -0.0042448075, 7.6853111e-05),
    11: (9.000009, 0.0587881, -0.030349591, -0.03028372, 0.023286558, -0.0041204174),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.939, 0.6893, 1.54488),
    (-3.5746, 0.0999, None),
    (-6.2191, 0.25, 1.63351),
    (7.9919, 0.5595, None),  # 5
    (-1.0892, 0.5146, 1.54488),
    (-0.852, 0.2423, None),
    (-29.1286, 0.55, 1.63351),
    (4.9895, 0.4839, None),
    (-3.6571, 0.25, 1.54488),  # 10
    (239.3851, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.3762, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9529177B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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

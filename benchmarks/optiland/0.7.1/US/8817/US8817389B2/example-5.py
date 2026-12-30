"""Miniature camera lens, 4 elements, 4.21 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.21472, -0.0070134, 0.033523, -0.16331, 0.21611, -0.18981, 0.0, 0.0),
    2: (13.365, -0.13245, 0.12273, -0.075352, -0.12271, 0.080174, 0.0, 0.0),
    4: (20.0, -0.0027741, 0.22929, -0.18507, -0.063417, 0.16503, 0.0, 0.0),
    5: (-5.057, 0.15294, 0.21296, -0.33739, 0.42148, -0.15564, 0.0, 0.0),
    6: (-0.80936, -0.04148, -0.18101, 0.39674, -0.54309, 0.55613, -0.30714, 0.049077),
    7: (-2.5573, -0.16444, 0.032789, -0.0035037, 0.035609, 0.00014681, -0.017004, 0.0046559),
    8: (-20.0, -0.064761, 0.029318, -0.0046741, -0.0019021, 0.00016523, 0.00011377, -1.1852e-05),
    9: (-13.381, -0.056728, 0.018387, -0.0058367, 0.0010848, -0.00011383, 2.3914e-06, 2.1022e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.396, 0.541, 1.544),  # 1
    (12.987, 0.012, None),
    (INF, 0.054, None),
    (-21.882, 0.24, 1.64),
    (5.468, 0.982, None),  # 5
    (-1.327, 0.488, 1.544),
    (-0.938, 0.03, None),
    (-96.154, 0.983, 1.544),
    (2.053, 0.8, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.423, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817389B2/example-5")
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

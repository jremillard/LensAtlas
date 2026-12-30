"""Miniature camera lens, 6 elements, 3.27 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.6131, -0.0051346, 0.21835, -0.89151, 0.76028, 2.0819, -3.6132),
    3: (1.0, -0.04114, 0.014079, 0.20928, -1.1346, 0.68377, -0.24595),
    4: (-1.4529, -0.22182, 0.52109, -1.2685, 1.2051, 0.020388, -1.8529),
    5: (-1.1402, -0.29462, 0.29669, -0.26672, 0.086264, -0.2706, 0.12493),
    6: (0.91498, -0.19115, -0.038366, 0.097293, -0.0988, -0.10843, 0.12559),
    7: (1.0, -0.057057, -0.15618, 0.041068, -0.016683, -0.0042395, 0.014445),
    8: (-1.5933, 0.35216, -0.89238, 1.1122, -0.9443, 0.59484, -0.17905),
    9: (-2.8576, 0.11951, -0.28261, 0.32869, -0.24349, 0.133, -0.03271),
    10: (-2.4883, -0.16304, 0.17002, -0.095172, 0.015033, 0.0011006, -0.00024562),
    11: (-5.3171, -0.049893, -0.0087973, 0.1041, -0.085626, 0.026126, -0.0026663),
    12: (-20.0, -0.12101, 0.036759, -0.0067267, 0.00051874, 0.0001436, -2.4339e-05),
    13: (-4.4562, -0.077847, 0.026008, -0.0068669, 0.0011516, -0.00011549, 5.0679e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.055, None),  # 1
    (2.839, 0.384, 1.544),
    (-34.904, 0.1, None),
    (5.049, 0.251, 1.64),
    (2.895, 0.154, None),  # 5
    (6.193, 0.585, 1.544),
    (-4.975, 0.405, None),
    (-0.978, 0.261, 1.64),
    (-1.805, 0.05, None),
    (5.501, 0.761, 1.544),  # 10
    (-0.921, 0.088, None),
    (3.447, 0.43, 1.544),
    (0.689, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.385, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643957B2/example-2")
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

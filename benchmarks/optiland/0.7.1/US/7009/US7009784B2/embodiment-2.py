"""Small camera lens, 4 elements, 4.9 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.00078982, -0.064843, -0.0066742, 0.0),
    2: (2.33, -0.061688, 0.0057802, 0.0),
    4: (7.8059, -0.047936, 0.0079572, 0.0),
    5: (0.0, -0.00078795, -0.018639, -0.0075368),
    6: (-0.92508, 0.23395, -0.064281, 0.0004906),
    7: (-1.0226, 0.082018, 0.016439, -0.00072317),
    8: (-12.345, 0.00067656, -3.67e-05, 0.0),
    9: (-0.0, 0.0014777, -0.00086051, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-300.0, 0.58, 1.5256),  # 1
    (-4.47, 0.05, None),
    (INF, 0.18, None),
    (3.09, 0.73, 1.5256),
    (39.05, 0.79, None),  # 5
    (-0.71, 0.5, 1.5839),
    (-1.34, 0.07, None),
    (2.58, 2.0, 1.5256),
    (172.93, 2.13, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009784B2/embodiment-2")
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

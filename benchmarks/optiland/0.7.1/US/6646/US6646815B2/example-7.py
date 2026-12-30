"""Zoom lens, 7 elements, 8.25 to 23.4 mm, f/2.88 to 5.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (17.34, 7.22, 0.5, 3.23807),
    2: (7.51, 13.99, 0.57, 3.234232),
    3: (1.71, 25.5, 0.64, 3.224627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.73983, 9.4365e-06, 9.9024e-07, -2.7669e-08, 2.8153e-10),
    6: (-0.207546, -2.2812e-05, 2.5032e-07, -2.2068e-08, 5.4685e-10),
    12: (-863.78, 0.00047474, 1.2905e-06, 9.5112e-07, -3.7423e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (352.892, 1.1, 1.7725),  # 1
        (7.759, 4.07, None),
        (15.041, 2.0, 1.84666),
        (31.135, d4, None),
        (INF, 1.4, None),  # 5
        (10.501, 3.54, 1.8061),
        (-153.442, 0.2, None),
        (13.935, 1.79, 1.7432),
        (-16.479, 1.12, 1.80518),
        (9.574, 1.32, None),  # 10
        (-87.968, 3.03, 1.69895),
        (214.039, d12, None),
        (27.534, 2.0, 1.72916),
        (-46.977, d14, None),
        (INF, 2.97, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6646815B2/example-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = focal_length(build(table[0:4], first=1))
out["f_group2"] = focal_length(build(table[5:12], first=6))
out["f_group3"] = focal_length(build(table[12:14], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

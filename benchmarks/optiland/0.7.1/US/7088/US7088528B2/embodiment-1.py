"""Miniature camera lens, 2 elements, 3.88 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (-4.0745, -0.0018805, 0.21433, -0.0021934, -0.084643, -0.00076625, -0.005516, -5.2935e-05, 0.0078333, -1.562e-07),
    2: (-8.8053, -0.00014739, 0.13597, -0.0089841, 0.11562, 0.0011486, -0.062875, 0.00028489, 0.01484, 7.2171e-07),
    3: (-5.8078, -0.0063892, 0.033547, -0.073035, 0.0047785, 0.013592, 0.0039501, -0.0051694, 0.001236, 0.0),
    4: (-13.813, 0.013748, 0.11463, -0.16157, 0.018012, 0.0424, -0.012415, -0.005754, 0.0022176, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3593, 1.07, 1.49023),  # 1
    (2.0342, 0.77, None),
    (1.9183, 0.76, 1.49023),
    (2.7125, 1.47, None),
    (INF, 0.3, 1.5168),  # 5
    (INF, -0.001958, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7088528B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

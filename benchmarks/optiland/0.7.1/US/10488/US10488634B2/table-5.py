"""Wide-angle lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.833, 0.0105597, -0.0316719, -0.0859068),
    5: (0.0, 0.00814672, -0.0489068, -0.855631),
    6: (0.0, 0.0735158, -0.00132619, -0.000359462),
    7: (0.0, -0.00199401, 0.00736079, -0.00245849),
    8: (0.0, 0.0406819, 0.0325297, -0.000402299),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.41, 1.5311),  # 1
    (0.69, 0.69, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (3.267, 1.26, 1.5311),  # 5
    (-1.196, 0.14, None),
    (4.069, 1.34, 1.5311),
    (-2.191, 1.47, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10488634B2/table-5")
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

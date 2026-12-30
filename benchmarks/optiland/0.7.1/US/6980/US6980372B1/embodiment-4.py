"""Compact camera lens of three plastic lenses, f/3.4, embodiment 4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1154, 0.5139, -1.71, 76.32, 2940.0),
    2: (10.29, 4.678, -337.9, -3139.0, 450200.0),
    5: (0.5483, 6.432, -659.7, 60070.0, -2437000.0),
    6: (-0.2113, 8.971, -1.252, 104.8, -2112.0),
    7: (31.34, 0.1331, -0.4695, 4.197, -40.96),
    8: (55.7, -5.629, 16.33, -27.46, 60.4),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.295, 0.282, 1.525),  # 1
    (0.724, 0.0125, None),
    (INF, 0.0104, None),
    (INF, 0.0647, None),
    (-0.256, 0.2297, 1.525),  # 5
    (-0.366, 0.0209, None),
    (2.636, 0.2506, 1.525),
    (9.313, 0.0695, None),
    (INF, 0.1044, 1.5),
    (INF, 0.209, None),  # 10
    (INF, 0.0001391879, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980372B1/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))

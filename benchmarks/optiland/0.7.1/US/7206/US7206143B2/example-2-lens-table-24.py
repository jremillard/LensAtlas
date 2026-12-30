"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (9.8341, -0.019352, -0.0076597, 0.011751, -0.00302),
    5: (5.6454, 0.0076981, -0.012103, 0.0017503, 0.0),
    6: (-0.3129, 0.12046, -0.03025, 0.0028452, 0.0),
    7: (-2.808, 0.017112, 0.0028871, 0.0008479, -2.1154e-05),
    8: (-3.471, -0.0077556, -0.002897, 0.00036257, 0.0),
    9: (-4.4996, -0.0077876, -0.0020916, 0.00016683, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.9693, 0.8432, 1.60311),
    (-16.864, 0.2987, None),
    (-8.5522, 0.6, 1.58423),
    (6.3335, 0.4281, None),  # 5
    (-2.802, 0.85, 1.52542),
    (-1.8737, 0.2, None),
    (2.0672, 0.94, 1.52542),
    (1.7549, 1.6712, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-2-lens-table-24")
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

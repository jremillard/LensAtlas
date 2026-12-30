"""Camera lens, 6 elements, 5.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0013536, -2.0128e-05, 1.9772e-06),
    11: (-1.0, -0.00039891, 9.724e-06, -4.4165e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.119, 1.2, 1.6691),  # 1
    (2.944, 2.12, None),
    (14.9, 1.8, 1.84666),
    (-158.0, 1.54, None),
    (INF, 2.87, None),  # 5
    (-11.166, 2.3, 1.58913),
    (-5.31, 0.1, None),
    (16.042, 2.65, 1.7725),
    (-8.263, 1.2, 1.84666),
    (21.273, 0.51, None),  # 10
    (9.969, 2.15, 1.755),
    (-128.547, 3.54, None),
    (INF, 5.0, 1.51633),
    (INF, 0.004345, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999337A/embodiment-1")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[11:-1])
print(json.dumps(out))

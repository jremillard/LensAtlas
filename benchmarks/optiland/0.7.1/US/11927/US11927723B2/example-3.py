"""Wide-angle lens, 9 elements, 10.21 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000329512, -1.74347e-06, -5.39848e-08, 3.85932e-10),
    2: (0.0, 0.000852223, -1.67993e-05, 1.7058e-07, -4.79887e-10),
    15: (0.0, -0.000882748, 3.74824e-06, 0.0, 0.0),
    16: (0.0, -4.7511e-05, -1.27201e-05, 0.0, 0.0),
    17: (0.0, -0.000523871, 2.35842e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.941, 3.0, 1.55332),  # 1
    (33.254, 4.57, None),
    (48.223, 0.8, 2.001),
    (5.316, 9.16, None),
    (32.237, 0.5, 1.90366),  # 5
    (8.497, 1.74, 1.6727),
    (-9.508, 2.91, None),
    (INF, 2.74, None),
    (35.331, 2.05, 1.497),
    (-9.796, 2.42, None),  # 10
    (-15.369, 4.6, 1.497),
    (-4.496, 0.91, 2.00272),
    (-15.623, 2.34, None),
    (60.499, 4.0, 1.6935),
    (147.527, 0.1, None),  # 15
    (9.263, 3.52, 1.76802),
    (485.398, 2.37, None),
    (INF, 1.0, 1.51633),
    (INF, 1.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11927723B2/example-3")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[16:-1])
print(json.dumps(out))

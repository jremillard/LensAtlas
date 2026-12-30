"""Wide-angle lens, 7 elements, 10.19 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.94983e-05, -7.98981e-07, 0.0),
    2: (0.0, 0.000187777, -1.69133e-06, 1.57584e-08),
    12: (507.374, -0.00143699, 1.18112e-05, 0.0),
    13: (0.0, -0.000187271, 2.43586e-05, 0.0),
    14: (0.0, 6.77818e-05, 8.73334e-06, 0.0),
    15: (0.0, -0.00243181, 3.81106e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.211, 2.5, 1.49171),  # 1
    (22.019, 8.09, None),
    (-184.149, 3.0, 1.6727),
    (6.662, 9.47, None),
    (73.659, 1.03, 1.8707),  # 5
    (-15.158, 4.34, None),
    (INF, 3.1, None),
    (14.557, 1.41, 1.497),
    (-15.016, 4.19, None),
    (-6.284, 0.46, 1.95906),  # 10
    (-28.261, 1.19, None),
    (111.969, 2.81, 1.5316),
    (-6.079, 0.1, None),
    (60.016, 4.0, 1.5316),
    (788.576, 2.38, None),  # 15
    (INF, 1.0, 1.51633),
    (INF, 1.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11927723B2/example-2")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))

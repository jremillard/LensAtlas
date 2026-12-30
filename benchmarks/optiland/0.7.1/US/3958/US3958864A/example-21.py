"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    14: (-1.0, -0.3343118, 0.04551811),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.89012, 0.085099, 1.713),  # 1
    (1.09793, 0.354786, None),
    (15.69091, 0.425843, 1.69895),
    (-3.02092, 0.002124, None),
    (1.19673, 0.160708, 1.78831),  # 5
    (0.60664, 0.299594, None),
    (1.07641, 0.324029, 1.744),
    (-0.74046, 0.346817, 1.60342),
    (2.68377, 0.068552, None),
    (-2.24088, 0.094884, 1.717),  # 10
    (-1.03112, 0.25191, None),
    (-0.59687, 0.036333, 1.80518),
    (-12.68244, 0.032165, None),
    (-2.68675, 0.119173, 1.63854),
    (-0.73659, 0.002336, None),  # 15
    (-4.98373, 0.165864, 1.78831),
    (-0.85877, 1.3907, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-21")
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
out["bf"] = focus(lens)
print(json.dumps(out))

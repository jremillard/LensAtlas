"""Miniature camera lens, 2 elements, 2.79 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.96875

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-8.46323, 1.75375, -5.77888, 19.1088, -35.115, 28.4005, 0.0, 0.0),
    4: (-2.38385, 0.404772, -0.465692, 10.3352, -39.3884, 79.5965, 153.489, -321.233),
    5: (2.51547, -0.399652, 0.900698, -6.95404, 18.5273, -24.2563, 0.0, 0.0),
    6: (30.0, -0.0560431, 0.0118903, -0.0465382, 0.0292407, -0.00710419, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.152, None),
    (0.831, 0.655, 1.56907),
    (1.649, 0.451, None),
    (-4.282, 1.3, 1.7308),  # 5
    (-22.684, 0.27, None),
    (INF, 0.5, 1.51633),
    (INF, 0.107, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8274745B2/example-9")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 6, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[5:-1])
out["f_e1"] = focal_length(build(ROWS[2:4], first=3))
out["f_e2"] = focal_length(build(ROWS[4:6], first=5))
lens = build(ROWS, angle=31.612)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Zoom lens, 8 elements, 5.51 to 15.82 mm, f/2.8 to 4.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d3, d7, d8, d14, d16, d21
    1: (1.157, 8.238, 5.647, 2.073, 0.994, 1.107127),
    2: (5.471, 3.924, 3.626, 3.422, 1.664, 1.110413),
    3: (8.096, 1.3, 0.936, 4.464, 3.314, 1.111812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00058146, -3.5256e-07, -1.11e-06, 9.7216e-09),
    9: (-0.2184, -0.00051506, -2.2707e-06, 2.5686e-07, -1.0482e-08),
    15: (0.0, -0.0002263, 1.7763e-05, -1.5096e-06, 9.3766e-08),
}  # fmt: skip


def rows(d3, d7, d8, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (19.09, 1.2, 1.84666),  # 1
        (14.752, 3.1, 1.60311),
        (-7692.387, d3, None),
        (-76.439, 0.84, 1.7725),
        (4.86, 1.81, None),  # 5
        (18.281, 1.76, 1.80518),
        (INF, d7, None),
        (INF, d8, None),
        (7.34, 2.64, 1.58913),
        (-22.121, 0.15, None),  # 10
        (8.024, 1.97, 1.72916),
        (52.493, 0.15, None),
        (14.042, 0.7, 1.84666),
        (4.08, d14, None),
        (10.182, 1.74, 1.58913),  # 15
        (1133.033, d16, None),
        (INF, 1.2, 1.54771),
        (INF, 1.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069743A/example-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

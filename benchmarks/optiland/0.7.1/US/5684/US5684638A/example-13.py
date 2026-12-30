"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (17.371, 6.956255),
    2: (8.019, 31.478731),
    3: (2.334, 72.667812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -5.1694e-05, -3.5383e-07, -2.0377e-09, 2.8897e-12, 0.0),
    7: (0.0, 3.563e-05, 4.9508e-09, 6.0186e-09, -7.1264e-11, 3.3744e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (17.746, 2.0, 1.49241),  # 1
        (12.174, 6.6, None),
        (61.82, 5.4, 1.7552),
        (25.407, 6.1, 1.56873),
        (-15.319, 1.0, None),  # 5
        (INF, d6, None),
        (-42.641, 3.5, 1.58423),
        (-25.256, 5.1, None),
        (-12.304, 1.6, 1.72916),
        (-52.821, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-13")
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

"""Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (8.349, 8.5),
    2: (1.552, 36.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.4118651e-06, 3.1939602e-07, -3.4980168e-09),
    11: (0.0, 0.00011905908, 2.3921033e-07, 4.6485914e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-525.996, 1.5, 1.73077),  # 1
        (10.96, 4.005, None),
        (-60.102, 1.5, 1.834),
        (-71.037, 0.15, None),
        (15.703, 3.41, 1.72047),  # 5
        (-484.431, 5.299, None),
        (20.33, 3.619, 1.48749),
        (-10.67, 1.4, 1.84666),
        (-17.722, 2.272, None),
        (-17.208, 1.35, 1.49176),  # 10
        (-13.36, d11, None),
        (-18.544, 2.286, 1.80518),
        (-13.991, 2.434, None),
        (-18.837, 1.35, 1.8061),
        (-28.759, 3.161, None),  # 15
        (-11.0, 1.4, 1.834),
        (-32.119, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-3")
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
print(json.dumps(out))

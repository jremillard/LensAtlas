"""Lens with several focus positions, 11 elements, 36 to 36.94 mm, f/3.6 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d20
    1: (INF, 11.274, 57.8002),
    2: (1434.993, 10.321, 58.75329),
    3: (177.0548, 3.464, 65.60998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 3.06e-06, 2.868e-09, -1.268e-11, 4.817e-16),
    20: (0.0, 7.658e-06, 9.964e-09, 2.314e-11, 0.0),
}  # fmt: skip


def rows(d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (53.064, 2.2, 1.7725),  # 1
        (23.194, 10.016, None),
        (59.563, 2.0, 1.72916),
        (24.124, 0.4, 1.527),
        (20.3, 12.107, None),  # 5
        (53.743, 5.485, 1.7552),
        (-1193.312, 2.137, None),
        (-192.777, 11.0, 1.51742),
        (-24.211, 2.0, 1.804),
        (-760.091, 0.165, None),  # 10
        (-440.523, 8.739, 1.51823),
        (-29.12, d12, None),
        (35.438, 5.24, 1.48749),
        (-61.231, 1.5, 1.84666),
        (-132.245, 9.424, None),  # 15
        (INF, 12.318, None),
        (97.265, 1.492, 1.84666),
        (47.378, 0.949, None),
        (182.535, 2.752, 1.58636),
        (-97.141, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6490101B2/embodiment-4")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))

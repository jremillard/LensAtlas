"""Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d11
    1: (2.6, 13.614, 6.217),
    2: (10.518, 4.042, 40.142),
    3: (13.366, 1.864, 60.731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -8.877e-05, -1.486e-06, 1.131e-08, -3.532e-12, -5.18e-12, 6.18e-14, 0.0, 0.0),
    3: (0.0, 0.000127, 1.474e-06, -1.943e-08, 1.691e-10, 4.41e-12, -7.593e-14, 0.0, 0.0),
    7: (0.0, 1.353e-05, -2.945e-07, -1.073e-08, 7.895e-11, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.000101, 5.891e-07, 5.875e-09, -5.32e-11, 0.0, 0.0, 0.0, 0.0),
    10: (-2.0433, -2.215e-05, 2.462e-07, 2.645e-09, -1.305e-10, 1.132e-12, 4.62e-16, -5.637e-17, 2.221e-19),
}  # fmt: skip


def rows(d5, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (23.924, 3.8, 1.623),  # 1
        (-28.636, 0.88, None),
        (-36.907, 1.24, 1.728),
        (39.334, 2.12, None),
        (INF, d5, None),  # 5
        (-9.1672, 1.52, 1.748),
        (-14.3339, 0.42, None),
        (43.866, 4.14, 1.591),
        (-11.895, d9, None),
        (-12.865, 1.2, 1.554),  # 10
        (211.548, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715096A/example-3")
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

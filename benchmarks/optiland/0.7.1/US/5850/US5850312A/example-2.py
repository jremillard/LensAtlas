"""Zoom lens, 6 elements, 39.1 to 87 mm, f/4.64 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (3.11, 15.61, 9.277393),
    2: (3.16, 7.98, 29.663546),
    3: (7.51, 3.21, 57.964103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.7463e-07, 7.2872e-08, -3.6425e-10, 0.0),
    3: (6.1963, -9.9201e-05, -1.0089e-06, 5.3956e-09, -6.4608e-11),
    11: (-2.7719, -0.00020403, 8.1619e-07, -4.3485e-09, 9.5073e-12),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (129.471, 2.0, 1.49241),  # 1
        (137.49, d2, None),
        (37.749, 2.0, 1.49241),
        (36.679, 1.42, None),
        (-119.576, 9.02, 1.6727),  # 5
        (25.855, 3.83, 1.62041),
        (-15.328, 1.0, None),
        (INF, d8, None),
        (-30.172, 4.1, 1.62004),
        (-15.345, 3.29, None),  # 10
        (-11.327, 1.8, 1.6968),
        (-142.902, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-2")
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

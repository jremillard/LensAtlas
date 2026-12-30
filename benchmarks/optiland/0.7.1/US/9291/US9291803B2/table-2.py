"""Zoom lens, 11 elements, 2.57 to 63.23 mm, f/1.85 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d21
    1: (0.72, 24.3, 11.06, 4.27, 4.45),
    2: (14.5, 10.52, 1.7, 8.41, 9.67),
    3: (23.69, 1.33, 2.35, 10.61, 6.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (15.2152, -0.000263889, 2.74803e-06, 5.16564e-08, -4.81128e-09),
    13: (1.07717, 3.01455e-05, -1.12904e-06, -1.899e-08, 0.0),
    14: (-92190400.0, 0.000304795, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (64.949, 1.1, 1.85478),  # 1
        (23.385, 4.01, 1.59522),
        (-309.884, 0.13, None),
        (24.302, 2.34, 1.883),
        (85.758, d5, None),  # 5
        (843.739, 0.45, 2.001),
        (5.509, 2.8, None),
        (-9.28, 0.6, 1.85135),
        (35.265, 0.32, None),
        (27.948, 1.79, 1.95906),  # 10
        (-15.904, d11, None),
        (INF, d12, None),
        (14.883, 1.79, 1.6935),
        (-7872.868, 1.7, None),
        (17.4, 3.73, 1.43875),  # 15
        (-12.1, 0.12, None),
        (18.586, 0.6, 2.001),
        (8.307, d18, None),
        (11.724, 5.05, 1.497),
        (-10.828, 0.6, 1.85478),  # 20
        (-19.206, d21, None),
        (INF, 1.78, 1.51633),
        (INF, 1.33, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291803B2/table-2")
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

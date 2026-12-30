"""Zoom lens, 10 elements, 39 to 195 mm, f/3.7 to 12.77. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d18
    1: (4.0, 17.97, 9.848975),
    2: (14.54, 7.59, 40.846936),
    3: (22.38, 1.0, 103.851053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.7238e-07, -2.4579e-09, 4.325e-09, 3.4388e-10),
    10: (-3.6504, -4.1257e-05, 2.5468e-06, -9.4561e-08, -1.0409e-10),
    11: (-0.1619, 1.3645e-05, 3.5216e-06, -1.3813e-07, 9.4317e-10),
    15: (0.6328, 2.5792e-05, -1.4904e-07, -8.2126e-11, 0.0),
    17: (-0.8135, -3.7173e-05, 3.9274e-07, -6.4019e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-34.582, 1.2, 1.834),  # 1
        (22.806, 4.05, 1.54814),
        (-34.307, 0.2, None),
        (28.254, 4.05, 1.51742),
        (-36.587, d5, None),  # 5
        (INF, 1.5, None),
        (-17.477, 1.2, 1.7725),
        (15.261, 4.15, 1.72825),
        (-31.063, 0.2, None),
        (76.964, 4.16, 1.56384),  # 10
        (-26.479, 0.8, None),
        (-20.613, 1.2, 1.80518),
        (34.024, 3.98, 1.6968),
        (-14.224, d14, None),
        (-56.86, 3.85, 1.80518),  # 15
        (-23.307, 2.95, None),
        (-12.861, 1.85, 1.72916),
        (71.092, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777799A/example-4")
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

"""Zoom lens, 18 elements, 4.21 to 166.22 mm, f/1.65 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.21  # no value depends on it

POSITIONS = {  # d9, d17, d18, d29, d32, d34
    1: (0.59, 50.42, 7.71, 3.39, 2.05, 5.394652),
    2: (40.47, 10.53, 2.67, 7.8, 2.69, 5.389126),
    3: (49.23, 1.78, 1.38, 2.48, 9.29, 5.362105),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.998413, 5.10413e-05, 1.58229e-07, 8.6147e-10),
    20: (0.0, 6.03316e-05, 1.20789e-07, 0.0),
}  # fmt: skip


def rows(d9, d17, d18, d29, d32, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (138.493, 1.5, 1.7725),  # 1
        (66.96, 2.6, None),
        (148.35, 1.6, 1.7725),
        (34.736, 8.63, 1.497),
        (-311.495, 0.15, None),  # 5
        (45.306, 5.61, 1.497),
        (-2267.302, 0.1, None),
        (51.929, 4.76, 1.497),
        (-341.108, d9, None),
        (377.256, 0.8, 1.7725),  # 10
        (9.158, 3.88, None),
        (-79.308, 0.6, 1.7725),
        (31.205, 2.3, None),
        (-18.86, 0.6, 1.6968),
        (99.424, 0.15, None),  # 15
        (34.807, 2.81, 1.85478),
        (-30.128, d17, None),
        (INF, d18, None),
        (10.99, 5.32, 1.497),
        (62.301, 0.1, None),  # 20
        (23.374, 3.53, 1.497),
        (-48.421, 1.88, None),
        (566.73, 0.7, 1.83481),
        (11.262, 0.49, None),
        (14.183, 0.6, 1.83481),  # 25
        (7.951, 4.65, 1.497),
        (-26.065, 0.14, None),
        (9.361, 2.32, 1.497),
        (48.003, d29, None),
        (-569.264, 0.78, 1.95906),  # 30
        (-23.698, 0.4, 1.91082),
        (7.369, d32, None),
        (10.978, 2.89, 1.497),
        (-14.977, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11391932B2/example-5")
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

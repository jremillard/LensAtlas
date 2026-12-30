"""Zoom lens, 13 elements, 6.69 to 63.03 mm, f/3.1 to 5.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d15, d22, d24, d27
    1: (0.75, 9.86, 14.05, 2.66, 9.44, 5.104898),
    2: (7.33, 4.36, 4.87, 2.78, 13.27, 10.32662),
    3: (15.29, 0.81, 0.5, 2.95, 23.82, 4.020084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0253272, 7.2594e-06, -3.82125e-07, 2.31405e-08, 2.3323e-10),
    16: (-0.416021, -5.25909e-05, -7.99241e-07, -3.79321e-10, 0.0),
    21: (-0.407748, -5.40459e-05, 1.43022e-06, -4.39568e-08, 1.62988e-09),
    25: (0.693554, 3.70565e-06, -8.05622e-07, 3.60423e-08, -4.98167e-10),
}  # fmt: skip


def rows(d5, d11, d15, d22, d24, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (43.287, 1.25, 1.84666),  # 1
        (22.5, 3.72, 1.59201),
        (337.014, 0.08, None),
        (22.221, 3.02, 1.7725),
        (85.423, d5, None),  # 5
        (241.556, 1.0, 1.84862),
        (7.319, 3.24, None),
        (-16.585, 0.75, 1.7725),
        (28.603, 0.05, None),
        (17.01, 1.58, 1.94595),  # 10
        (-268.954, d11, None),
        (INF, 8.75, 1.834),
        (INF, 1.2, None),
        (162.477, 0.5, 1.48749),
        (55.082, d15, None),  # 15
        (7.893, 3.12, 1.58913),
        (-31.205, 0.19, None),
        (-206.191, 0.55, 1.8061),
        (13.007, 1.72, None),
        (INF, 4.17, None),  # 20
        (11.285, 2.85, 1.497),
        (-42.485, d22, None),
        (-7.778, 0.55, 1.7432),
        (-12.738, d24, None),
        (22.07, 2.49, 1.6935),  # 25
        (-43.37, 0.55, 1.84666),
        (-10000.0, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7889436B2/example-5")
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

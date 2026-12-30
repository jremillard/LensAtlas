"""Zoom lens, 13 elements, 4.41 to 188.7 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d27
    1: (0.65, 29.76, 10.62, 3.0, 3.83, 6.04),
    2: (14.21, 5.71, 11.22, 4.51, 4.72, 12.02),
    3: (58.67, 0.69, 0.71, 10.26, 20.37, 1.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.278153, 3.58043e-06, -5.74597e-07, -9.47184e-08),
    14: (0.0, 0.00021854, -6.62032e-06, 0.0),
    17: (0.0, 3.24109e-05, -1.82397e-05, 0.0),
    18: (0.0, 2.68288e-05, -1.08004e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d27):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (101.105, 1.2, 1.834),  # 1
        (43.926, 4.8, 1.497),
        (-155.81, 0.05, None),
        (36.264, 3.2, 1.48749),
        (110.572, d5, None),  # 5
        (210.583, 0.6, 1.83481),
        (7.859, 4.4, None),
        (-20.576, 0.5, 1.804),
        (56.048, 0.05, None),
        (19.337, 1.93, 1.94595),  # 10
        (351.895, d11, None),
        (INF, d12, None),
        (8.865, 2.75, 1.4971),
        (-39.282, 2.57, None),
        (25.521, 0.4, 1.8061),  # 15
        (9.249, 0.8, None),
        (16.149, 2.8, 1.4971),
        (-20.284, 0.0, None),
        (INF, d19, None),
        (-31.957, 0.4, 1.502),  # 20
        (22.373, d21, None),
        (18.688, 2.2, 1.5316),
        (-42.69, 0.3, None),
        (-30.447, 0.5, 1.60737),
        (3846.825, 0.2, None),  # 25
        (98.915, 1.2, 1.48749),
        (-32.207, d27, None),
        (INF, 1.0, 1.51633),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9971131B2/embodiment-3")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))

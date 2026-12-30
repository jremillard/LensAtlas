"""Zoom lens, 11 elements, 38.8046 to 183.3269 mm, f/3.93 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.507, 2.7339, 4.801, 21.1065, 7.911),
    2: (13.1188, 4.163, 3.3719, 12.0517, 29.3939),
    3: (23.2186, 5.4403, 2.0946, 7.1695, 51.6425),
    4: (28.7528, 6.2791, 1.2558, 3.893, 76.1403),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.11017e-05, -9.75638e-09, 6.25157e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (84.2784, 4.27, 1.48749),  # 1
        (-36.5885, 1.381, 1.84666),
        (-60.1436, d3, None),
        (-32.9779, 1.0, 1.835),
        (28.5643, 0.879, None),  # 5
        (22.4693, 3.767, 1.76182),
        (-40.8743, d7, None),
        (-19.4738, 1.0, 1.835),
        (249.0346, d9, None),
        (165.9035, 2.512, 1.5145),  # 10
        (-19.097, 1.256, None),
        (INF, 1.884, None),
        (33.9949, 3.767, 1.48749),
        (-15.7174, 1.0, 1.84666),
        (-25.9351, d15, None),  # 15
        (1628.8734, 3.391, 1.7552),
        (-32.9521, 0.242, None),
        (-194.3115, 1.256, 1.835),
        (84.9315, 6.123, None),
        (-16.7244, 1.507, 1.8042),  # 20
        (-325.1428, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946145A/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))

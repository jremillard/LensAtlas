"""Zoom lens, 13 elements, 1 to 9.07 mm, f/1.85 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d27
    1: (0.163, 3.295, 1.337, 0.29, 0.452668),
    2: (2.309, 1.149, 0.445, 1.182, 0.451659),
    3: (3.313, 0.145, 1.333, 0.294, 0.452707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (1.90068, -0.0268514, -0.0018499, 0.00219751, -0.000709103),
    19: (-0.444054, -0.00532129, -0.00430771, 0.000165972, 0.00300693),
    20: (1.440071, -0.024763, -0.00941675, 0.00381926, -0.00365922),
    21: (0.0, 0.0083737, 0.00172757, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d15, d17, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (15.5497, 0.145, 1.92286),  # 1
        (5.2554, 0.594, 1.755),
        (-35.5258, 0.036, None),
        (4.1675, 0.35, 1.835),
        (13.2312, d5, None),  # 5
        (13.2312, 0.073, 1.883),
        (1.6464, 0.316, None),
        (-1.7372, 0.073, 1.835),
        (2.0883, 0.336, 1.92286),
        (-10.6137, d10, None),  # 10
        (INF, 0.309, None),
        (4.5831, 0.799, 1.883),
        (-3.0345, 0.082, None),
        (-2.3375, 0.073, 1.84666),
        (-13.1923, d15, None),  # 15
        (4.3011, 0.437, 1.48749),
        (-2.5447, d17, None),
        (-6.3905, 0.163, 1.6935),
        (2.1222, 0.234, None),
        (2.2351, 0.561, 1.7725),  # 20
        (-5.4255, 0.405, None),
        (-37.9247, 0.091, 1.92286),
        (4.5382, 0.218, None),
        (4.2752, 0.358, 1.48749),
        (-4.197, 0.857, None),  # 25
        (INF, 0.372, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369313B2/embodiment-1")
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

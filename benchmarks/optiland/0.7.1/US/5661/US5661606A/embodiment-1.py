"""Zoom lens, 8 elements, 1 to 2.773 mm, f/3.61 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (1.4747, 0.0, 1.56968),
    2: (0.3334, 0.2148, 2.214735),
    3: (0.0325, 0.3719, 2.686564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 0.109922, 0.0842904, 0.115588, 0.15307),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (2.3395, 0.0648, 1.79631),  # 1
        (0.8014, 0.2227, None),
        (3.724, 0.0012, 1.49521),
        (2.4357, 0.0648, 1.77279),
        (1.0595, 0.168, None),  # 5
        (1.1807, 0.1457, 1.80458),
        (3.3328, d7, None),
        (0.8342, 0.1457, 1.58913),
        (-11.7341, 0.0648, None),
        (INF, 0.0162, None),  # 10
        (0.7653, 0.1134, 1.51823),
        (3.4769, 0.0405, None),
        (-2.7268, 0.2389, 1.79504),
        (0.6045, 0.0445, None),
        (1.3878, 0.1498, 1.60342),  # 15
        (-1.3877, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5661606A/embodiment-1")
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

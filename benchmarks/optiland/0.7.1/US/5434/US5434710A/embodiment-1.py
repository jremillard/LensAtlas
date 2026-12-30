"""Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17
    1: (42.52, 7.74, 38.852478),
    2: (16.83, 5.85, 54.695412),
    3: (2.0, 3.9, 80.810985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -3.7466e-05, -8.2306e-08, 5.0944e-10, -5.1942e-12),
}  # fmt: skip


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.667, 2.07, 1.72916),  # 1
        (27.088, 8.05, None),
        (148.822, 1.55, 1.734),
        (32.842, 4.56, None),
        (30.12, 4.14, 1.78472),  # 5
        (49.266, d6, None),
        (22.035, 3.83, 1.5725),
        (-2974.406, 0.1, None),
        (35.604, 2.21, 1.63854),
        (97.166, 1.24, None),  # 10
        (-61.647, 1.0, 1.78472),
        (60.047, d12, None),
        (INF, 1.0, None),
        (32.774, 4.77, 1.65844),
        (-42.286, 2.87, None),  # 15
        (-98.504, 2.48, 1.757),
        (38.557, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434710A/embodiment-1")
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

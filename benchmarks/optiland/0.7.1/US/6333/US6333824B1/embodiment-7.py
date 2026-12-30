"""Zoom lens, 7 elements, 29 to 78.68 mm, f/4.6 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12
    1: (8.6357, 9.116651),
    2: (4.0, 26.881694),
    3: (1.1, 57.028818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (38.885, 0.00032185, 1.0117e-05, -4.2093e-07, 1.9157e-08),
    8: (-97.091, -0.00015964, 1.1607e-05, -2.1807e-07, 2.289e-09),
}  # fmt: skip


def rows(d7, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (263.919, 1.35, 1.79952),  # 1
        (30.5668, 0.15, 1.5254),
        (43.0132, 2.5161, None),
        (72.402, 1.2, 1.72342),
        (12.479, 5.6274, 1.60311),  # 5
        (-9.4997, 0.8, None),
        (INF, d7, None),
        (-33.35, 0.25, 1.5254),
        (-44.5032, 1.8, 1.61293),
        (-20.6465, 3.8446, None),  # 10
        (-7.9658, 1.3, 1.741),
        (-32.9097, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333824B1/embodiment-7")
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

"""Zoom lens, 10 elements, 28.8 to 63.501 mm, f/4.1 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.9532, 3.422641),
    2: (6.0443, 16.767094),
    3: (1.6792, 38.498685),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -7.999e-06, 1.303e-07, -7.531e-10, 1.224e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.953, 3.3, 1.7481),  # 1
        (29.483, 3.2, None),
        (-32.528, 2.0, 1.84042),
        (11.289, 8.6, 1.57501),
        (-38.408, 0.6, None),  # 5
        (25.045, 2.4, 1.6968),
        (INF, 0.5, None),
        (INF, 3.6, 1.51823),
        (-11.569, 1.7, 1.86074),
        (-16.99, 2.44, None),  # 10
        (INF, 1.2, 1.7552),
        (-104.218, d12, None),
        (-18.297, 3.3, 1.80218),
        (-13.294, 2.5, None),
        (-12.299, 1.4, 1.80384),  # 15
        (-18.0, 2.8, None),
        (-12.6, 1.3, 1.62041),
        (-88.747, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-3")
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

"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (29.574, 34.3),
    2: (13.056, 47.0),
    3: (2.638, 67.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.364, 2.234e-06, 1.5985e-08, -8.9313e-11, 0.0),
    6: (0.0, -2.5333e-06, 2.8475e-08, -1.114e-09, 1.4457e-11),
    11: (-0.0011, -0.0003482, -2.5868e-06, 5.1062e-09, 0.0),
    12: (0.0, -0.00021561, -1.392e-06, 1.8243e-08, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (67.754, 1.8, 1.79952),  # 1
        (14.17, 6.0, None),
        (20.722, 4.0, 1.84666),
        (32.608, d4, None),
        (INF, 1.0, None),  # 5
        (14.824, 5.47, 1.58913),
        (-21.336, 1.5, 1.74077),
        (-110.555, 7.23, None),
        (-51.819, 1.8, 1.6968),
        (-239.289, 2.56, None),  # 10
        (-34.054, 1.8, 1.49241),
        (-40.21, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-9")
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

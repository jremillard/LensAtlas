"""Zoom lens for a compact camera, 7 elements, 28.84 to 54.5 mm, f/3.6 to 3.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d14
    1: (1.4982, 9.4277, 7.8654),
    2: (3.697, 6.9076, 12.9336),
    3: (5.4706, 4.3696, 20.381),
    4: (6.9324, 2.2473, 29.5356),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.4876, 9.94177e-05, 4.55246e-07, -3.21845e-09, 5.95439e-11),
    11: (-3.5856, 4.19305e-05, 1.0118e-08, 3.50672e-10, 6.34925e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-21.9551, 1.124, 1.8061),  # 1
        (-55.8857, 0.125, None),
        (29.2848, 2.996, 1.6516),
        (-34.8723, d4, None),
        (INF, 2.497, None),  # 5
        (-12.3396, 3.746, 1.62041),
        (-25.6332, 0.125, None),
        (35.2613, 1.873, 1.8061),
        (14.021, 4.994, 1.66547),
        (-16.2504, d10, None),  # 10
        (-35.3452, 2.497, 1.68893),
        (-28.0856, 2.747, None),
        (-13.6763, 1.124, 1.6935),
        (311.8111, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6108137A/example-4")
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

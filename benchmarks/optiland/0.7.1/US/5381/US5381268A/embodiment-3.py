"""Zoom lens, 7 elements, 24.7 to 48.5 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d14
    1: (22.3784, 0.0617, 42.8844),
    2: (9.6394, 4.0617, 48.9972),
    3: (1.1355, 8.0617, 58.2525),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (-0.225, 0.0043415, 3.9263e-06, -4.2548e-08, 1.9288e-10, -9.541e-13),
}  # fmt: skip


def rows(d4, d13, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (61.023, 1.8, 1.6968),  # 1
        (14.836, 12.33, None),
        (21.172, 2.6, 1.86074),
        (25.206, d4, None),
        (27.871, 3.5, 1.72342),  # 5
        (269.269, 3.3, None),
        (29.543, 3.0, 1.78797),
        (-251.274, 0.8, None),
        (-39.853, 6.0, 1.86074),
        (23.83, 0.7, None),  # 10
        (35.131, 1.2, 1.80411),
        (15.328, 5.0, 1.57501),
        (-20.671, d13, None),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381268A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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

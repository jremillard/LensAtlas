"""Zoom lens, 8 elements, 29 to 78 mm, f/4.1 to 10.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (7.26, 6.818524),
    2: (3.64, 23.01984),
    3: (1.84, 44.706056),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.12e-05, 3.075e-06, -2.39e-08),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (15.423, 2.46, 1.53172),  # 1
        (144.0, 0.9, None),
        (-11.652, 1.2, 1.834),
        (25.647, 0.0, None),
        (25.647, 3.6, 1.48749),  # 5
        (-10.788, 0.2, None),
        (38.823, 3.6, 1.6393),
        (-6.818, 1.2, 1.83481),
        (-12.734, 1.0, None),
        (INF, d10, None),  # 10
        (-29.73, 1.92, 1.58547),
        (-13.423, 1.54, None),
        (-11.785, 1.2, 1.83481),
        (-22.643, 2.4, None),
        (-8.58, 1.5, 1.83481),  # 15
        (-26.041, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6172819B1/embodiment-2")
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

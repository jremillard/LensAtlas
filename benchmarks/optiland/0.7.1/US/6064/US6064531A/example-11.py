"""Zoom lens, 8 elements, 27.8 to 72.6 mm, f/4.53 to 9.86. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d15
    1: (1.464, 8.768, 7.296188),
    2: (9.421, 1.0, 41.072363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.61115, 0.000207866, -4.64123e-06, 1.09961e-06, -4.0948e-08),
    13: (-0.57518, 0.000151294, -1.4708e-09, 2.22744e-09, -4.06807e-11),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.001, 3.19, 1.54814),  # 1
        (34.01, 1.123, None),
        (73.387, 1.0, 1.84666),
        (24.053, d4, None),
        (INF, 0.786, None),  # 5
        (-11.357, 1.0, 1.72916),
        (-32.139, 0.2, None),
        (22.892, 1.0, 1.84666),
        (14.691, 2.668, 1.58313),
        (-9.829, 1.384, None),  # 10
        (-8.229, 2.288, 1.69895),
        (-7.828, d12, None),
        (-10.639, 0.35, 1.52288),
        (-13.278, 1.5, 1.48749),
        (57.842, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-11")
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
print(json.dumps(out))

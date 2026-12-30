"""Wide-angle zoom lens for a reflex camera, 11 elements, 18.5 to 33.96 mm, f/4.2 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d8, d11, d21
    1: (15.79, 7.44, 37.0),
    2: (8.3, 4.49, 44.72),
    3: (1.4, 1.4, 58.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -1.3622e-06, 2.2292e-07, -9.3503e-10),
    6: (-1.0, -4.269e-05, 1.4252e-07, -1.1913e-09),
}  # fmt: skip


def rows(d8, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (39.064, 1.5, 1.7725),  # 1
        (14.978, 8.14, None),
        (52.559, 1.5, 1.7725),
        (18.834, 4.39, None),
        (57.522, 2.2, 1.52538),  # 5
        (29.625, 2.5, None),
        (81.563, 3.37, 1.80518),
        (-119.619, d8, None),
        (24.173, 4.07, 1.53172),
        (-22.887, 1.6, 1.834),  # 10
        (-141.368, d11, None),
        (INF, 1.7, None),
        (84.072, 2.25, 1.54814),
        (-48.523, 0.1, None),
        (31.665, 3.57, 1.51742),  # 15
        (-19.374, 1.5, 1.79952),
        (-193.96, 6.98, None),
        (82.77, 1.5, 1.84666),
        (21.319, 1.15, None),
        (486.411, 2.52, 1.6968),  # 20
        (-27.05, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853497B2/embodiment-3")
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

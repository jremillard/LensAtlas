"""Wide-angle zoom lens for a reflex camera, 12 elements, 18.62 to 33.81 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d23
    1: (16.21, 7.69, 37.0),
    2: (8.42, 4.77, 44.82),
    3: (1.4, 1.4, 58.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 8.7937e-06, 1.3764e-07, -5.8615e-10),
    6: (-1.0, -3.8471e-05, 6.5361e-08, -8.8873e-10),
}  # fmt: skip


def rows(d8, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (42.8, 1.5, 1.7725),  # 1
        (14.9, 7.49, None),
        (55.963, 1.5, 1.7725),
        (18.556, 3.61, None),
        (41.459, 2.2, 1.52538),  # 5
        (27.768, 3.22, None),
        (92.741, 3.31, 1.80518),
        (-92.741, d8, None),
        (25.758, 3.8, 1.53172),
        (-25.758, 1.6, 1.834),  # 10
        (-379.03, d11, None),
        (INF, 1.7, None),
        (50.501, 2.45, 1.54814),
        (-50.501, 0.3, None),
        (37.704, 3.48, 1.51742),  # 15
        (-20.16, 1.5, 1.79952),
        (-225.0, 8.11, None),
        (98.268, 1.5, 1.84666),
        (22.534, 1.37, None),
        (197.685, 2.91, 1.48749),  # 20
        (-28.799, 0.1, None),
        (-170.4, 2.35, 1.48749),
        (-42.904, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853497B2/embodiment-4")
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

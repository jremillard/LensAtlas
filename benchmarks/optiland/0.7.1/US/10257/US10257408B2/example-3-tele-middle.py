"""Camera lens, 6 elements, 10.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 3.64583

ASPHERES = {  # surface: K, A4, A6
    1: (-26.6383, -0.00218872, 6.31429e-05),
    2: (2.08397, -0.00326063, 2.84905e-05),
    3: (0.110583, 0.000275665, -1.47214e-05),
    4: (-67.4747, 0.00316266, -8.64586e-05),
    5: (-1.66566, -0.00371526, 0.000134066),
    6: (0.541702, -0.00962595, 0.000170734),
    8: (3.16668, 0.00462242, 0.00018158),
    9: (1.69035, 0.00527071, 0.000169765),
    10: (1.13673, 3.2295e-06, 2.93792e-05),
    11: (2.99335, -0.00240678, 7.59485e-05),
    12: (-9.39873, -0.00270967, 5.48169e-05),
    13: (-8.61644, -0.00190799, 9.68595e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.658, 1.15, 1.6968),  # 1
    (8.092, 2.75, None),
    (3.713, 1.55, 1.5924),
    (-32.881, 0.5, None),
    (5.257, 0.8, 1.80518),  # 5
    (3.116, 0.43, None),
    (INF, 1.56, None),
    (-5.288, 1.2, 1.64),
    (-4.931, 0.59, None),
    (5.092, 1.65, 1.5924),  # 10
    (5.827, 1.37, None),
    (11.995, 1.0, 1.84666),
    (7.874, 3.44961, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10257408B2/example-3-tele-middle")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=20.26)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

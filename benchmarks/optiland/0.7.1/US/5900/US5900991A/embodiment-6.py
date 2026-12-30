"""Zoom lens, embodiment 6. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13
    1: (7.486, 8.462),
    2: (1.3, 43.554),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (200.0, 0.0002636552815117, 2.065717101246e-06, 3.455605321177e-08),
    8: (-20.7456495743, -0.0001588541299346, 2.244194501288e-06, -1.732353552749e-08),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-28.769, 1.74, 1.81474),  # 1
        (130.842, 0.79, None),
        (142.066, 3.76, 1.497),
        (-12.262, 1.72, None),
        (-30.785, 3.79, 1.497),  # 5
        (-9.729, 1.0, None),
        (INF, d7, None),
        (-24.667, 1.6, 1.80518),
        (-14.968, 3.0, None),
        (-12.921, 0.8, 1.834),  # 10
        (-50.856, 2.44, None),
        (-11.679, 0.8, 1.8042),
        (-23.879, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5900991A/embodiment-6")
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

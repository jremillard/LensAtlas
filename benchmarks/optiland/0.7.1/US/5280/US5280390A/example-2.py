"""Zoom lens, 9 elements, 25.86 to 48.5 mm, f/3.9 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (7.556, 9.474517),
    2: (1.49, 37.255886),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.4093905e-05, 7.8354397e-08, -1.1477075e-09),
    11: (0.0, 7.9716066e-05, 2.3533852e-06, -1.5660346e-08),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (166.507, 1.4, 1.835),  # 1
        (10.924, 4.404, None),
        (-29.75, 1.5, 1.73077),
        (-28.694, 0.15, None),
        (13.623, 3.712, 1.66047),  # 5
        (-310.028, 4.545, None),
        (24.058, 3.693, 1.48749),
        (-9.206, 1.4, 1.84666),
        (-15.887, 2.194, None),
        (-19.365, 1.4, 1.49176),  # 10
        (-14.762, d11, None),
        (-22.566, 2.699, 1.80518),
        (-12.537, 2.046, None),
        (-10.937, 1.35, 1.834),
        (-26.229, 2.1, None),  # 15
        (-13.217, 1.4, 1.834),
        (-33.075, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-2")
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

"""Zoom lens, 8 elements, 28.1 to 96.7 mm, f/4.6 to 10.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (2.5368, 11.8155, 6.052502),
    2: (9.181, 5.3303, 23.543336),
    3: (13.5008, 1.001, 55.494082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0226, 0.0001037, 6.2929e-07, -1.4207e-08, 1.9763e-11),
    13: (1.3723, 0.00011318, 4.3172e-07, -1.899e-10, 5.9852e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-45.9439, 1.5051, 1.84666),  # 1
        (-158.3527, 0.2059, None),
        (18.8068, 2.5887, 1.51823),
        (-106.4175, d4, None),
        (-14.6617, 1.2516, 1.7),  # 5
        (18.6143, 0.2316, None),
        (18.6488, 1.4565, 1.78472),
        (-148.8422, 0.7319, None),
        (INF, 0.9084, None),
        (18.9592, 2.6589, 1.78472),  # 10
        (9.6268, 4.0922, 1.63246),
        (-15.4897, d12, None),
        (-15.7416, 2.6406, 1.71736),
        (-13.0658, 1.0895, None),
        (-11.369, 1.2559, 1.63246),  # 15
        (96.8487, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025960A/lens-table-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

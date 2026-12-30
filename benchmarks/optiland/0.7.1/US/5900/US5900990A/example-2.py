"""Zoom lens, 4 elements, 36.35 to 67.43 mm, f/3.62 to 6.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (12.341, 9.960683),
    2: (7.595, 22.73574),
    3: (4.0, 40.68525),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, 0.0, -0.00025405213, 0.0, -1.2624317e-06, 0.0, -1.8462206e-09, 0.0, 3.4377056e-11, 0.0, 0.0),
    2: (0.0, 0.0, -0.00023195853, 0.0, -7.2322378e-07, 0.0, 1.0437014e-08, 0.0, 7.6243109e-11, 0.0, 0.0),
    5: (0.0, 2.9258116e-05, 4.8758947e-05, 2.4770911e-06, -1.0222139e-07, -4.4579524e-08, 2.8561957e-08, -2.1649707e-09, -1.4381362e-11, -1.6882466e-12, 6.9523861e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (24.492, 2.45, 1.92248),  # 1
        (16.99, 3.75, None),
        (92.77, 3.8, 1.58913),
        (-12.982, d4, None),
        (-37.898, 3.35, 1.5251),  # 5
        (-22.588, 4.45, None),
        (-10.35, 1.0, 1.6968),
        (-41.659, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5900990A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

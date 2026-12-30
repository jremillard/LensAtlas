"""Zoom lens, 12 elements, 11.28 to 21.58 mm, f/2.85 to 3.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.56  # no value depends on it

POSITIONS = {  # d12, d23, d26
    1: (31.08093, 31.17858, 0.000151),
    2: (12.31967, 39.41545, 0.000307),
    3: (1.1614, 48.78522, 0.000539),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0594, 2.7803e-05, 2.6653e-08, 1.2883e-10, -4.5315e-13),
    19: (-3.9272, 1.9632e-07, -1.6423e-09, 6.5837e-10, -4.6274e-12),
    20: (-1.4876, 2.3962e-05, 3.2194e-10, -6.9462e-11, 0.0),
}  # fmt: skip


def rows(d12, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (37.9971, 2.7, 1.7725),  # 1
        (19.8432, 3.9342, None),
        (23.5755, 2.9, 1.8061),
        (12.7136, 9.2523, None),
        (-187.9502, 1.65, 1.8044),  # 5
        (35.7083, 5.8602, None),
        (49.4731, 4.1297, 1.74077),
        (-70.428, 4.90179, None),
        (-54.6099, 1.6, 1.883),
        (-278.977, 0.0838, None),  # 10
        (95.8088, 2.9377, 1.78472),
        (346.5293, d12, None),
        (INF, 1.0, None),
        (25.3573, 3.6315, 1.53172),
        (-52.9963, 6.4475, None),  # 15
        (-61.0441, 3.1275, 1.48749),
        (-15.8985, 1.6782, 1.83481),
        (305.973, 0.3071, None),
        (32.1687, 9.4367, 1.58913),
        (-23.3127, 0.2016, None),  # 20
        (-43.2385, 1.3987, 1.8044),
        (24.1298, 7.9524, 1.48749),
        (-18.5139, d23, None),
        (INF, 4.65, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943958B2/example-2")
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

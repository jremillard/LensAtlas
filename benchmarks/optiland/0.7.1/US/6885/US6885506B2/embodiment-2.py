"""Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.3-5.8, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d11, d14, d19, d22, d29
    1: (15.54, 26.18, 2.39, 15.4, 40.06447),
    2: (12.31, 12.56, 2.52, 15.27, 48.2521),
    3: (6.86, 4.39, 7.5, 10.28, 60.15274),
    4: (1.51, 3.1, 15.49, 2.3, 78.75684),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 8.3218e-07, 1.8285e-08, -5.4982e-11),
    7: (-1.0, 8.6049e-06, -2.3086e-08, 1.1096e-10),
    23: (-1.0, -2.8311e-05, -3.4547e-09, -3.2575e-11),
}  # fmt: skip


def rows(d11, d14, d19, d22, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (79.276, 1.6, 1.804),  # 1
        (22.879, 0.3, 1.527),
        (18.377, 5.75, None),
        (42.505, 1.6, 1.7725),
        (22.746, 0.86, None),  # 5
        (20.801, 2.5, 1.52538),
        (24.676, 8.35, None),
        (-71.771, 1.5, 1.6968),
        (71.771, 0.16, None),
        (46.627, 4.1, 1.84666),  # 10
        (761.058, d11, None),
        (69.053, 5.04, 1.59551),
        (-23.456, 1.6, 1.834),
        (-89.4, d14, None),
        (49.46, 4.14, 1.51633),  # 15
        (-36.708, 0.2, None),
        (43.573, 5.11, 1.51633),
        (-25.073, 1.3, 1.85026),
        (-1098.297, d19, None),
        (-59.457, 3.14, 1.84666),  # 20
        (-25.425, 1.3, 1.7859),
        (135.314, d22, None),
        (-2678.694, 0.3, 1.527),
        (-113.799, 5.42, 1.55963),
        (-23.286, 0.1, None),  # 25
        (99.154, 6.53, 1.51633),
        (-28.885, 1.03, None),
        (-43.52, 1.5, 1.85026),
        (62.884, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885506B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

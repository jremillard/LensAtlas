"""Zoom lens, 12 elements, 22.5 to 78 mm, f/4.1 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23
    1: (1.87, 9.806, 5.4, 30.67468),
    2: (14.604, 4.189, 1.21, 44.32456),
    3: (21.719, 1.81, 0.77, 48.80653),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -7.1856e-05, -2.6052e-07, 2.2685e-10, -1.1743e-11, 1.502e-14),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (105.189, 1.3, 1.8335),  # 1
        (49.269, 6.1, 1.58913),
        (-507.117, 0.1, None),
        (29.478, 4.56, 1.7545),
        (56.439, d5, None),  # 5
        (36.467, 1.1, 1.834),
        (9.278, 5.09, None),
        (-31.258, 1.0, 1.7545),
        (21.659, 0.1, None),
        (16.555, 3.7, 1.7985),  # 10
        (-52.248, 0.92, None),
        (-16.197, 1.3, 1.6968),
        (-46.193, d13, None),
        (INF, 0.8, None),
        (25.517, 3.35, 1.60311),  # 15
        (-24.538, 0.1, None),
        (24.105, 5.0, 1.51742),
        (-12.147, 1.34, 1.80741),
        (62.656, d19, None),
        (28.821, 4.76, 1.51742),  # 20
        (-17.785, 1.62, None),
        (-128.506, 1.44, 1.8075),
        (33.569, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815321A/embodiment-1")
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

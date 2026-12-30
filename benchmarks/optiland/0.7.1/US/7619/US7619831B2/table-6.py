"""Zoom projection lens, 11 elements, 15.91 to 30.75 mm, f/2.29 to 3.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d19, d21
    1: (21.52, 34.0, 0.4966043),
    2: (7.37, 46.61, 0.4744419),
    3: (1.03, 57.57, 0.4680358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-17.153, 4.5589e-05, -7.8931e-08, 4.348e-10, -1.1593e-12, 2.206e-15),
    14: (-111.48, 1.7176e-05, 1.009e-07, -1.4778e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.609, 2.0, 1.80139),  # 1
        (13.936, 7.16, None),
        (-55.261, 4.47, 1.8042),
        (62.939, 3.54, 1.71736),
        (-42.793, 3.49, None),  # 5
        (-14.809, 1.4, 1.7725),
        (-32.264, 0.2, None),
        (-4189.768, 2.81, 1.8061),
        (-46.197, d9, None),
        (25.051, 5.26, 1.60311),  # 10
        (-81.366, 6.45, None),
        (-32.301, 1.0, 1.7859),
        (20.9, 4.52, 1.66955),
        (-95.786, 0.2, None),
        (35.518, 8.74, 1.497),  # 15
        (-24.11, 0.5, None),
        (-257.077, 2.22, 1.8042),
        (19.857, 7.77, 1.48749),
        (-33.461, d19, None),
        (INF, 3.0, 1.48745),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619831B2/table-6")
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

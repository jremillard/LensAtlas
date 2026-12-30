"""Wide projection lens for a flat television, 14.99 mm, field 66 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.75  # no value depends on it
DISTANCE = 450.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (4.962903, 9.226e-06, -2.2374e-09),
    2: (-1.10154, 1.42531e-05, 1.7211e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.11788, 3.8, 1.492),  # 1
    (27.04569, 11.13842, None),
    (98.74432, 2.6, 1.589128),
    (25.77401, 9.930264, None),
    (-31.29662, 2.8, 1.755199),  # 5
    (67.49116, 4.282723, None),
    (220.74214, 8.773917, 1.603419),
    (-44.24024, 0.2, None),
    (112.26585, 9.423619, 1.581439),
    (-55.00218, 61.353965, None),  # 10
    (INF, 10.715968, None),
    (-127.00206, 2.8, 1.716998),
    (19.19043, 8.979675, 1.755199),
    (-66.44009, 7.543979, None),
    (183.11477, 7.792129, 1.487489),  # 15
    (-21.06304, 2.2, 1.755198),
    (38.99451, 8.486305, 1.487489),
    (-44.24024, 0.2, None),
    (55.00218, 8.598881, 1.60311),
    (-55.00218, 5.0, None),  # 20
    (INF, 1.0, 1.516798),
    (INF, 1.5, None),
    (INF, 1.0, 1.516798),
    (INF, 1.5, 1.55),
    (INF, 55.2, 1.846662),  # 25
    (INF, 0.7, 1.516798),
    (INF, 2.5, None),
    (INF, 1.1, 1.516798),
    (INF, 0.0, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6471359B1/table-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

"""Camera lens, 7 elements, 30.58 to 22.78 mm, f/3.56 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d12
    1: (INF, 1.8, 20.76),
    2: (54.957, 8.03, 14.53),
    3: (23.921, 15.76, 6.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.76681e-05, 5.98e-07, -1.5278e-08, 1.43938e-10),
    2: (-1.928, 0.000134322, -4.22036e-08, -1.92115e-08, 2.61862e-10),
    9: (0.0, -2.91531e-05, -1.57669e-07, 4.01153e-09, -6.93487e-11),
    10: (0.0, 6.90386e-05, 1.92499e-07, -2.21848e-09, -4.27557e-12),
    11: (0.0, -1.30994e-05, 1.29625e-06, -3.73529e-08, 3.33059e-10),
    12: (0.0, -1.62184e-05, 1.04955e-06, -3.25661e-08, 2.89548e-10),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-93.408, 1.2, 1.58913),  # 1
        (9.578, 1.31, None),
        (14.081, 2.89, 1.72342),
        (-41.422, 3.77, None),
        (INF, 7.0, None),  # 5
        (-8.131, 0.8, 1.76182),
        (-58.304, 3.21, 1.7859),
        (-12.09, 0.1, None),
        (30.612, 4.36, 1.497),
        (-13.083, d10, None),  # 10
        (-151.046, 1.0, 1.53071),
        (16.484, d12, None),
        (588.028, 3.22, 1.90043),
        (-43.923, 15.44, None),
        (INF, 6.08, 1.51633),  # 15
        (INF, 0.75, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9791677B2/table-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))

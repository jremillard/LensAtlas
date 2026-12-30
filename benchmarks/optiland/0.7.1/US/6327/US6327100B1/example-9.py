"""Zoom lens, 9 elements, 39 to 150.4 mm, f/4.39 to 13.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 8.63073, 7.190206),
    2: (8.74979, 4.19708, 29.109404),
    3: (11.94833, 1.5, 72.197446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.6099e-06, 1.1216e-07, -1.2384e-10, 2.3047e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    7: (0.0, -0.00022073, -1.4306e-05, 2.9491e-07, -1.8124e-08),
    8: (0.0, -0.00020275, -1.2809e-05, 1.1998e-07, -9.0718e-09),
    11: (0.0, 0.00012921, 5.2904e-07, 6.1501e-08, -8.1376e-10),
    12: (0.0, 0.00020154, -1.4695e-06, 4.023e-08, -3.9527e-10),
    14: (0.0, -6.0168e-05, 1.1649e-06, -2.1082e-08, 1.2439e-10),
    16: (0.0, 1.437e-05, 1.5096e-07, 6.4638e-10, 3.73e-11),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.0037, 2.95, 1.50811),  # 1
        (-33.0052, 0.8, 1.70076),
        (40.7995, d3, None),
        (INF, 1.0, None),
        (-22.95, 0.9, 1.69317),  # 5
        (177.1484, 0.2, None),
        (26.7782, 1.8013, 1.84666),
        (-71.1578, 0.4, None),
        (65.9232, 1.05, 1.8395),
        (13.1937, 4.6403, 1.49974),  # 10
        (-11.7339, d11, None),
        (-10.8109, 1.0, 1.74349),
        (-42.9282, 0.95, None),
        (-28.1164, 4.541, 1.84065),
        (-14.6344, 0.7777, None),  # 15
        (-12.0553, 1.35, 1.63957),
        (-77.1672, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-9")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.81 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26, d34
    1: (1.3, 19.4755, 4.2432, 3.457, 0.508366),
    2: (11.6908, 8.8546, 2.3898, 19.1096, 0.517721),
    3: (27.46, 3.6639, 1.3331, 34.1494, 0.533348),
    4: (32.4547, 1.3, 0.8, 41.8788, 0.547655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.559, 2.0089e-05, -1.0456e-08, 1.828e-09, -1.5326e-11),
    21: (-1.3038, -0.00016898, -1.3338e-06, 4.2693e-10, -8.0522e-11),
    23: (-0.938, 0.00012468, 4.1609e-07, -9.5581e-09, 7.335e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (71.1707, 1.2, 1.84666),  # 1
        (44.9397, 4.51, 1.497),
        (-223.0288, 0.5, None),
        (47.2799, 2.74, 1.64),
        (143.0742, d5, None),  # 5
        (540.3096, 1.0, 1.80139),
        (12.1138, 3.25, None),
        (-43.2307, 0.85, 1.7725),
        (24.0563, 0.1, None),
        (20.9512, 3.29, 1.84666),  # 10
        (-27.8419, 0.45, None),
        (-21.1048, 0.85, 1.741),
        (91.2436, d13, None),
        (INF, 0.5, None),
        (16.2326, 2.39, 1.603),  # 15
        (-43.8267, 0.1, None),
        (19.1663, 2.52, 1.497),
        (-21.0122, 1.82, 1.883),
        (32.7971, 1.86, None),
        (-9.0388, 1.0, 1.8061),  # 20
        (-11.6361, d21, None),
        (23.639, 2.75, 1.61881),
        (-19.2325, 0.53, None),
        (19.8235, 3.32, 1.603),
        (-20.048, 1.36, 1.7725),  # 25
        (13.4859, d26, None),
        (37.1724, 2.18, 1.497),
        (275.1742, 8.53, None),
        (INF, 1.0, 1.5168),
        (INF, 1.5, None),  # 30
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),
        (INF, 0.7, 1.5168),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907354B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

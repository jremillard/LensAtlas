"""Zoom lens, 13 elements, 9 to 25.69 mm, f/2.06 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (1.143, 8.501, 11.916, 4.791, 3.28),
    2: (7.007, 2.637, 7.803, 6.926, 5.255),
    3: (8.332, 1.312, 0.5, 6.932, 12.551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.2446e-05, 1.3671e-06, -1.1269e-08, 3.7237e-11, 4.6734e-15),
    6: (-2.2368, 0.00014014, 8.7243e-07, 2.3388e-08, -1.3967e-11, -8.4269e-13),
    12: (0.19597, 3.2377e-05, 1.6868e-06, 2.4332e-08, -4.8235e-10, 4.0295e-12),
    13: (40.06, 0.00016688, 4.6919e-06, 2.5739e-09, 1.0557e-10, -5.8813e-12),
    14: (-1.895, -1.5401e-05, 2.7551e-06, -4.9448e-08, 8.0347e-10, -1.0522e-11),
    22: (0.0, 4.3715e-05, -2.7242e-06, -2.2939e-08, 1.0303e-09, -1.7298e-11),
    23: (0.0, 0.00012676, -8.3953e-06, 7.5832e-08, -6.7301e-10, 1.2033e-12),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (29.008, 1.0, 1.80518),  # 1
        (17.96, 0.01, 1.5141),
        (17.96, 6.107, 1.72342),
        (76.662, d4, None),
        (1327.539, 1.312, 1.80139),  # 5
        (10.646, 6.905, None),
        (-9.917, 0.8, 1.7725),
        (-15.895, 0.15, None),
        (654.404, 1.471, 1.94595),
        (-53.268, d10, None),  # 10
        (INF, d11, None),
        (13.8, 2.85, 1.8208),
        (80.769, 0.754, None),
        (23.045, 0.9, 1.82115),
        (11.597, 0.01, 1.5141),  # 15
        (11.597, 5.048, 1.497),
        (-14.416, 0.15, None),
        (17.089, 0.6, 1.69895),
        (9.273, d19, None),
        (45.834, 2.945, 1.497),  # 20
        (-114.779, d21, None),
        (-79.334, 3.04, 1.53048),
        (INF, 2.94, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288853B2/example-1")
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

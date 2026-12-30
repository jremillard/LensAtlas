"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.47 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.07, 29.519, 5.843, 37.996719),
    2: (41.366, 9.146, 1.767, 64.121713),
    3: (53.61, 2.394, 1.0, 80.958748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.9888e-05, -3.904e-08, 8.4289e-11, 1.3403e-13),
    21: (5.5091, 2.3043e-05, -1.5129e-08, 5.5978e-10, -2.1966e-12),
    26: (-68.0889, 1.0757e-05, -3.209e-07, 2.3271e-09, -8.1168e-12),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (131.8145, 2.0, 1.85026),  # 1
        (66.7419, 7.5709, 1.497),
        (-1267.3183, 0.1, None),
        (60.4311, 6.4106, 1.603),
        (271.9391, d5, None),  # 5
        (280.298, 0.15, 1.55389),
        (116.0121, 1.2, 1.816),
        (14.8328, 6.7543, None),
        (-31.238, 1.0, 1.816),
        (55.8688, 0.1, None),  # 10
        (37.6211, 3.7843, 1.84666),
        (-42.5664, 1.8254, None),
        (-17.8616, 1.0, 1.788),
        (-25.2572, d14, None),
        (INF, 0.5, None),  # 15
        (35.4547, 2.5444, 1.603),
        (-49.0607, 0.1, None),
        (27.6369, 3.0607, 1.497),
        (-35.3391, 1.0, 1.85026),
        (849.7261, 3.0, None),  # 20
        (-39.3954, 0.1, 1.55389),
        (-39.5271, 1.0, 1.5168),
        (25.0, 1.459, 1.7552),
        (40.3853, 1.5, None),
        (INF, d25, None),  # 25
        (57.1912, 3.3608, 1.48749),
        (-26.1998, 0.5, None),
        (-31341.959, 3.499, 1.48749),
        (-19.9, 1.4, 1.744),
        (48.2777, 0.9461, None),  # 30
        (141.0745, 3.5724, 1.48749),
        (-25.6598, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238039B2/example-5")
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

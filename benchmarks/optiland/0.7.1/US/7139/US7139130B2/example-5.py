"""Zoom lens, 13 elements, 6.016 to 70.908 mm, f/2.858 to 2.892. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 35.55, 10.433, 2.0, 3.919169),
    2: (27.688, 8.562, 4.478, 7.956, 3.91698),
    3: (34.15, 2.1, 8.392, 4.041, 3.917942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, -8.99303e-05, 5.69615e-07, -6.03117e-08, 1.892e-09, -4.94814e-11, 9.88839e-13, -9.96777e-15),
    16: (-3.49357, -7.73408e-06, -6.03776e-07, 4.22809e-08, -1.35753e-08, 4.95999e-10, 3.03157e-11, -1.63321e-12),
    22: (0.0, 7.00962e-05, -2.91375e-06, 5.67294e-08, 2.65666e-09, 1.24278e-10, -2.38056e-11, 6.21427e-13),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (75.521, 1.5, 1.84666),  # 1
        (41.189, 7.8, 1.497),
        (-202.582, 0.15, None),
        (34.383, 4.7, 1.7725),
        (82.773, d5, None),  # 5
        (82.773, 0.7, 1.835),
        (7.916, 4.8, None),
        (-29.0, 0.7, 1.6968),
        (-500.0, 0.26, None),
        (34.185, 2.8, 1.84666),  # 10
        (-27.799, 1.25, 1.60602),
        (43.0, d12, None),
        (INF, 1.7, None),
        (13.466, 1.8, 1.72916),
        (413.357, 4.56, None),  # 15
        (15.37, 1.9, 1.66547),
        (-700.0, 0.7, 1.84666),
        (12.477, d18, None),
        (16.956, 2.45, 1.6968),
        (-16.956, 1.2, 1.835),  # 20
        (100.0, 2.25, 1.5145),
        (-32.044, d22, None),
        (INF, 2.7, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7139130B2/example-5")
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

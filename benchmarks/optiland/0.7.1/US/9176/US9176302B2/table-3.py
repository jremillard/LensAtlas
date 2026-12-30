"""Miniature camera lens, 5 elements, 3.816 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 2.00815

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.86759, 0.012023, -0.0046045, -0.033458, 0.041005, 0.0088762, -0.15201, 0.1025),
    3: (-454.47, -0.041819, -0.067246, 0.037634, -0.059607, 0.049968, 0.046079, -0.041423),
    4: (119.43, -0.024686, -0.084559, 0.11848, -0.063233, 0.076654, 0.012097, -0.031586),
    5: (0.27057, -0.0069241, 0.031396, 0.063328, -0.077813, 0.079283, 0.0028929, -0.013551),
    6: (-411.6, -0.012914, -0.010187, 0.018485, 0.0, 0.0, 0.0, 0.0),
    7: (-72.716, -0.011487, 0.011134, 0.003742, 0.0, 0.0, 0.0, 0.0),
    8: (1.1474, 0.0075871, -0.040194, 0.058991, -0.018543, -0.0012172, -0.0012343, 0.00054304),
    9: (-4.2813, -0.11581, 0.046431, -0.015514, 0.010867, -0.0011005, -5.2043e-05, -0.00022753),
    10: (5.7526, -0.12565, 0.024357, 0.00039315, -0.00047095, 1.1723e-05, 1.3332e-05, -2.9767e-06),
    11: (-6.4928, -0.067052, 0.020099, -0.0053892, 0.00078402, -4.1807e-05, -3.7905e-06, 4.2913e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.54221, 0.12, 1.5441),  # 1
    (INF, 0.52, 1.5441),  # 2: stop
    (-12.75467, 0.05, None),
    (12.90064, 0.26, 1.6355),
    (2.22425, 0.34, None),  # 5
    (33.00891, 0.37, 1.5441),
    (-11.003, 0.485, None),
    (-2.15212, 0.59, 1.5441),
    (-0.79044, 0.055, None),
    (5.7622, 0.41, 1.5441),  # 10
    (0.755, 0.5, None),
    (INF, 0.3, 1.5441),
    (INF, 0.5, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9176302B2/table-3")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=36.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Miniature camera lens, 4 elements, 1.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.485254

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.929, 0.061807, -0.019653, 0.0036433, -0.00028286, 2.2128e-06, 0.0),
    2: (-12.0008, 0.10665, -0.063678, 0.022928, -0.0045698, 0.00044866, -1.6718e-05),
    4: (20.3667, -0.25094, 0.93575, -6.1312, 19.527, -32.107, 21.523),
    5: (7.9284, -0.2544, 0.13784, -1.1005, 2.165, -1.9472, 0.65683),
    6: (-2.211, 0.12755, -0.14281, -0.022632, 0.055795, -0.018187, 0.0018761),
    7: (-4.0445, 0.20651, 0.18327, -0.51541, 0.36546, -0.11068, 0.012465),
    8: (-6.2138, -0.0093809, -0.20258, 0.035539, 0.044755, -0.017298, 0.0015072),
    9: (-2.9989, -0.13484, -0.034918, 0.05476, -0.022877, 0.0044359, -0.00033669),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.838, 0.5179, 1.65),  # 1
    (-3.2641, 0.7462, None),
    (INF, 0.2208, None),
    (-33.6367, 0.7763, 1.55),
    (-7.4822, 0.2016, None),  # 5
    (2.929, 0.8642, 1.55),
    (-1.2434, 0.05, None),
    (0.9968, 0.35, 1.67),
    (0.5499, 0.413, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.55, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-22")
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
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

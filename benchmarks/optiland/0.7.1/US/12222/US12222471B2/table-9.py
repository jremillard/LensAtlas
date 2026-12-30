"""Miniature camera lens, 5 elements, 8.15 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 2.91013

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.016233, -0.00076063, 0.00078281, -0.0014124, 0.002474, -0.0019226, 0.00081474, -0.00014452, -2.6396e-06, 4.3056e-06),
    3: (-233.49, 0.0099852, 0.051268, -0.15042, 0.24839, -0.25303, 0.16202, -0.063079, 0.013627, -0.0012478),
    4: (-52.87, -0.011069, 0.067461, -0.16582, 0.30293, -0.38009, 0.30688, -0.1501, 0.040651, -0.0048249),
    5: (1.7853, -0.14066, 0.21724, -0.71418, 1.9976, -3.6236, 4.1544, -2.9123, 1.1394, -0.19177),
    6: (2.0582, 0.046968, 0.057265, -0.0011019, -0.046285, 0.11379, -0.13654, 0.087986, -0.029464, 0.0040037),
    7: (-1227800.0, 0.083611, 0.041984, 0.037207, -0.18465, 0.33169, -0.36066, 0.23475, -0.08462, 0.01327),
    8: (-22.599, -0.032102, 0.052069, -0.075866, 0.058227, -0.026283, 0.007242, -0.0012018, 0.00011089, -4.4398e-06),
    9: (1.4847, -0.093344, 0.12963, -0.10319, 0.049432, -0.014891, 0.0028342, -0.00032617, 2.0311e-05, -5.1058e-07),
    10: (3.9393, -0.20183, 0.16659, -0.0772, 0.019119, -0.0020839, -6.9514e-05, 4.3421e-05, -4.2608e-06, 1.4172e-07),
    11: (-8668.2, -0.10147, 0.042578, -0.0022826, -0.0060325, 0.0028413, -0.00063804, 8.0605e-05, -5.5186e-06, 1.5989e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.129, 0.501, 1.5444),  # 1
    (INF, 0.656, 1.5444),  # 2: stop
    (-12.94, 0.441, None),
    (5.175, 0.108, 1.67),
    (2.068, 0.257, None),  # 5
    (-9.704, 0.375, 1.5444),
    (-173.971, 2.112, None),
    (-4.817, 0.792, 1.67),
    (-3.84, 0.17, None),
    (-7.921, 0.741, 1.5444),  # 10
    (-31.085, 0.295, None),
    (INF, 0.248, 1.5168),
    (INF, 0.995, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12222471B2/table-9")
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
lens = build(ROWS, angle=13.655)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

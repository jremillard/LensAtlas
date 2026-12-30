"""Camera lens, 13 elements, 35.83 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 13.1717

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -1.31063e-05, 2.43229e-08, 1.15265e-10, -4.05893e-13),
    20: (0.0, -9.87225e-06, -5.90682e-09, -5.30564e-11, -3.11497e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.601, 1.48, 1.73122),  # 1
    (19.002, 2.9, None),
    (175.708, 3.22, 1.90475),
    (-44.186, 1.84, None),
    (-28.498, 1.5, 1.92306),  # 5
    (-1621.147, 2.36, None),
    (223.118, 3.72, 1.95567),
    (-54.278, 3.89, None),
    (INF, 3.11, None),
    (62.581, 3.78, 1.95024),  # 10
    (-47.175, 2.02, None),
    (-215.898, 2.0, 1.73062),
    (37.088, 4.73, None),
    (-51.553, 4.25, 1.49856),
    (-11.43, 2.0, 1.62687),  # 15
    (178.922, 0.5, None),
    (32.576, 5.94, 1.49696),
    (-27.819, 2.55, 2.00083),
    (-24.108, 1.0, None),
    (-36.587, 2.0, 1.92759),  # 20
    (-31.471, 1.38, None),
    (-59.334, 3.87, 1.49724),
    (-29.232, 8.77, None),
    (-21.535, 1.0, 1.5747),
    (-144.181, 20.8, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11977323B2/table-7")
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
lens = build(ROWS, angle=31.13)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

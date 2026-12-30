"""Miniature camera lens, 3 elements, 1.74 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.719008

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.25235, 0.075841, -4.6561, 37.1, -194.88, 613.33, -1133.6, 952.19, 0.0, 0.0),
    3: (300.39, -0.53448, 1.892, 29.824, -802.55, 6774.7, -26082.0, 39635.0, 0.0, 0.0),
    5: (1.2833, -3.8021, 61.493, -941.66, 10308.0, -77555.0, 382530.0, -1138600.0, 1800900.0, -1114000.0),
    6: (-1000.0, -8.3152, 92.106, -893.54, 6174.1, -28440.0, 83575.0, -147300.0, 139350.0, -53016.0),
    7: (-3.9549, -0.14023, -3.1846, 12.638, -26.085, 33.43, -27.347, 13.887, -3.9875, 0.49464),
    8: (-2.2862, -0.79904, 0.50586, 1.2649, -3.7646, 4.7674, -3.5117, 1.5481, -0.37938, 0.039824),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.355, None),  # 1
    (1.631, 0.34, 1.5444),
    (-9.783, 0.015, None),
    (INF, 0.346, None),  # 4: stop
    (-1.247, 0.302, 1.5444),  # 5
    (-3.939, 0.24, None),
    (0.442, 0.37, 1.5444),
    (0.541, 0.848, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11573399B2/table-13")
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
lens = build(ROWS, angle=44.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

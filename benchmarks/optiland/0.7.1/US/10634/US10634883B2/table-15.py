"""Wide-angle lens, 3 elements, 1.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3605

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.9, -0.000144501, -0.000176232, -0.000181688),
    5: (0.0, -0.0625114, -0.00342311, -0.0599524),
    6: (0.0, 0.127754, -0.000204095, 0.00112632),
    7: (0.0, 0.0146587, -0.00809568, -0.00113369),
    8: (0.0, 0.0567497, 0.0443781, 0.000374011),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.41, 1.5311),  # 1
    (0.776, 0.8, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (2.882, 1.12, 1.49236),  # 5
    (-1.101, 0.14, None),
    (-13.536, 0.85, 1.5311),
    (-1.442, 1.71, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-15")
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
lens = build(ROWS, angle=80.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

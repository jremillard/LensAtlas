"""Wide-angle lens, 3 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.285214

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.901, -0.000212393, -0.0052165, -0.00335526),
    5: (0.0, 0.0131534, 0.0018122, -0.595567),
    6: (0.0, 0.0347209, -0.000709867, -0.000730787),
    7: (0.0, 0.00122046, 0.00177026, -0.000533329),
    8: (0.0, 0.0572954, 0.0156246, 0.000688808),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.7, 0.42, 1.585),  # 1
    (0.72, 0.71, None),
    (INF, 0.08, None),
    (INF, 0.07, None),
    (4.452, 1.29, 1.5311),  # 5
    (-1.262, 0.14, None),
    (3.992, 0.92, 1.5311),
    (-2.313, 1.79, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-10")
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
lens = build(ROWS, angle=82.25)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

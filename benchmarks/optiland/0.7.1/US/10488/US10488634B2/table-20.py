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
EPD = 0.285045

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.923, -0.00819834, -0.00328514, -4.23689e-05),
    5: (0.0, 0.00979696, 0.0172624, -0.848186),
    6: (0.0, 0.032206, 6.42515e-06, -0.00241793),
    7: (0.0, 0.00448063, 0.000183041, 0.00020203),
    8: (0.0, 0.0604075, 0.0129127, 0.000425864),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.003, 0.42, 1.5311),  # 1
    (0.71, 0.7, None),
    (INF, 0.08, None),
    (INF, 0.07, None),
    (4.432, 1.27, 1.5311),  # 5
    (-1.271, 0.14, None),
    (4.665, 0.89, 1.585),
    (-2.293, 1.72, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-20")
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

"""Wide-angle lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.358627

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.854, 0.0195794, -0.0313316, -0.0361411),
    5: (0.0, -0.00156137, -0.0259638, -0.285807),
    6: (0.0, 0.0671372, -0.000948013, -0.000419508),
    7: (0.0, 0.000143546, -0.00505785, -0.00036619),
    8: (0.0, 0.0506637, 0.0135514, -0.000428145),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.862, 0.41, 1.5311),  # 1
    (0.688, 0.71, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (3.878, 1.26, 1.5311),  # 5
    (-1.214, 0.14, None),
    (6.81, 0.9, 1.5311),
    (-1.902, 1.76, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-6")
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
lens = build(ROWS, angle=80.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

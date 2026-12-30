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
EPD = 0.286349

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.855, 0.0640408, 0.00980767, 0.0325727),
    5: (0.0, -0.063378, -0.00469, 0.666947),
    6: (0.0, -0.0184952, -0.00807561, -0.00411028),
    7: (0.0, -0.0199942, 0.0582285, -0.00669696),
    8: (0.0, 0.0992888, 0.0150361, 0.0211181),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.36, 1.5311),  # 1
    (0.71, 0.63, None),
    (INF, 0.06, None),
    (INF, 0.04, None),
    (103.173, 0.94, 1.5311),  # 5
    (-1.082, 0.12, None),
    (3.291, 0.79, 1.5311),
    (-2.041, 1.75, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-2")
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

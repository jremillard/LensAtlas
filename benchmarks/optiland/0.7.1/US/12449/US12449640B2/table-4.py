"""Camera lens, 7 elements, 8.758 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 6.12516

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00041819422, -7.5283287e-06, -9.1982304e-09, -1.9021301e-08, 8.2965064e-10, -2.3464025e-11, 0.0),
    4: (0.0, -0.00032861488, -5.2631022e-06, -3.9046962e-08, -7.7596891e-10, -5.4353054e-11, -1.0459621e-13, 0.0),
    12: (0.0, -0.0033564302, -1.9532312e-05, 5.6389325e-06, -1.8127486e-07, -1.1239438e-08, 1.0814989e-09, -2.4777305e-11),
    13: (0.0, -0.0047077616, -2.8475151e-05, -1.1213061e-06, 1.4458535e-06, -2.4194129e-07, 1.5389787e-08, -3.8569471e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-18.4652, 0.998, 1.5481),  # 1
    (8.59874, 2.964, None),
    (42.98107, 3.5, 1.8062),
    (-15.60883, 3.407, None),
    (INF, 2.771, None),  # 5
    (9.8945, 3.654, 1.497),
    (-11.12066, 0.5, 1.7888),
    (-22.21528, 0.1, None),
    (25.80698, 0.5, 1.7888),
    (6.98348, 3.753, 1.816),  # 10
    (-20.69446, 0.1, None),
    (9.24551, 1.292, 1.693),
    (4.29146, 2.194, None),
    (INF, 0.4, 1.5168),
    (INF, 2.96, None),  # 15
    (INF, 0.5, 1.5168),
    (INF, 0.55, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12449640B2/table-4")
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
lens = build(ROWS, angle=30.55)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

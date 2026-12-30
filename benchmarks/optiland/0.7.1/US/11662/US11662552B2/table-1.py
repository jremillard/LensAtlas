"""Telephoto lens, 7 elements, 15.5 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 5.23501

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.761, 0.000662, 8.6e-05, -3e-06, 1e-06, -1.14e-07),
    5: (0.0, 0.00455, -0.00015, -1.6e-05, 3e-06, -1.36e-07),
    6: (0.0, -0.00246, 0.000441, -4.7e-05, 6e-06, -2.89e-07),
    7: (0.0, -0.0145, 0.00179, -0.0005, 8.6e-05, -1.3e-05),
    8: (0.0, -0.00832, 0.00258, -0.000744, 0.000102, -1.4e-05),
    9: (0.0, -0.00868, 0.00334, -0.00125, 0.000159, -7e-06),
    10: (0.0, 0.0155, -0.00386, -0.00173, 0.000392, -1.7e-05),
    11: (0.0, 0.0212, -0.004, 0.000144, 0.000332, -0.000113),
    12: (0.0, -0.0245, 0.00335, 0.0022, -0.000485, -3.9e-05),
    13: (0.0, -0.0248, 0.00547, -0.000646, -2e-05, 1.1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.25, 1.723),  # 1
    (INF, 2.25, 1.723),
    (INF, 1.32, None),
    (4.172, 2.262939, 1.537),
    (-5.486, 0.03, None),  # 5
    (-7.809, 1.023728, 1.621),
    (3.32, 0.311996, None),
    (5.461, 1.860203, 1.679),
    (-62.307, 0.999982, None),
    (-7.5, 0.652353, 1.621),  # 10
    (-20.523, 0.036444, None),
    (13.646, 0.943852, 1.547),
    (6.769, 1.0, None),
    (INF, 0.7, 1.723),
    (INF, 0.7, 1.723),  # 15
    (INF, 1.0, None),
    (INF, 0.11, None),
    (INF, 3.384, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11662552B2/table-1")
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
lens = build(ROWS, angle=8.93)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

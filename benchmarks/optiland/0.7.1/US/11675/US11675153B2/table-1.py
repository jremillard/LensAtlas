"""Wide-angle lens, 8 elements, 3.64 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.33824

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (46.7, 0.0105, -0.00174, 0.000215, -1.96e-05, 1.24e-06, -5.33e-08, 1.47e-09, -2.33e-11, 1.62e-13),
    4: (0.46, 0.0104, -0.00158, 1.66e-05, 4.14e-05, -9.56e-06, 1.1e-06, -7.24e-08, 2.61e-09, -4e-11),
    15: (22.85, -0.00445, -4.74e-05, -6.13e-05, 1.37e-05, -1.64e-06, 9.67e-08, -2.16e-09, 0.0, 0.0),
    16: (-15.93, -0.000341, -0.000231, 1.61e-05, -7.73e-07, 1.78e-08, -2.04e-11, -3.7e-12, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.27, 0.8, 1.73),  # 1
    (5.59, 2.71, None),
    (-199.1, 0.8, 1.67),
    (4.9, 1.78, None),
    (8.73, 2.29, 2.0),  # 5
    (INF, 0.72, None),
    (-7.37, 3.0, 1.5),
    (-10.29, 0.81, None),
    (INF, 0.54, None),
    (10.44, 2.36, 1.6),  # 10
    (-3.88, 0.5, 1.72),
    (-17.9, 0.1, None),
    (8.21, 2.3, 1.5),
    (-10.33, 2.88, None),
    (-30.34, 2.53, 1.81),  # 15
    (-79.04, 0.1, None),
    (INF, 0.21, 1.52),
    (INF, 0.78, None),
    (INF, 0.5, 1.52),
    (INF, 0.83, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11675153B2/table-1")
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
lens = build(ROWS, angle=69.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Telephoto lens, 7 elements, 17 mm, f/2.787. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 6.10186

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.0505, 1.77e-16, -4.51e-16, 4.41e-16, -2.23e-16, 6.48e-17, -1.13e-17, 1.17e-18, -6.62e-20, 1.58e-21),
    5: (51.3, 0.0123, -0.00404, 0.000899, -0.000129, 1.17e-05, -6.51e-07, 2.17e-08, -3.92e-10, 2.94e-12),
    6: (-59.0, 0.00968, -0.00525, 0.0026, -0.0009, 0.000205, -3.04e-05, 2.8e-06, -1.47e-07, 3.37e-09),
    7: (-25.7, 0.00048, 0.00362, 0.00235, -0.0026, 0.000961, -0.00019, 2.16e-05, -1.33e-06, 3.47e-08),
    8: (-13.0, 0.0196, -0.00196, 0.000878, -0.00121, 0.000538, -0.000119, 1.45e-05, -9.34e-07, 2.5e-08),
    9: (5.06, 0.0387, -0.0194, 0.00516, -0.000892, 0.000102, -7.42e-06, 3.3e-07, -8.08e-09, 8.34e-11),
    10: (10.3, -0.00942, 0.00649, -0.00545, 0.00285, -0.000995, 0.000224, -3.08e-05, 2.32e-06, -7.2e-08),
    11: (-35.3, -4.29e-16, 4.44e-15, -1.2e-14, 1.66e-14, -1.32e-14, 6.18e-15, -1.68e-15, 2.45e-16, -1.48e-17),
    12: (0.444, 0.00256, 8.35e-05, 7.86e-06, -4.84e-07, 1.93e-09, 4.07e-10, -1.13e-11, 1.21e-13, -4.8e-16),
    13: (0.441, 0.00174, 4.89e-05, -2.97e-06, 6.05e-08, -6.95e-10, 4.95e-12, -2.21e-14, 7.61e-17, -1.17e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.722),  # 1
    (INF, 4.0, 1.722),
    (INF, 0.5, None),
    (4.4338, 2.0, 1.536),
    (-29.4907, 0.03, None),  # 5
    (95.25, 1.0444, 1.667),
    (-4.0179, 0.1833, None),
    (-2.5361, 0.6087, 1.667),
    (5.8198, 0.4428, None),
    (7.7905, 1.0, 1.667),  # 10
    (-32.3495, 0.8958, None),
    (-3.265, 1.0, 1.536),
    (-4.067, 8.0, None),
    (INF, 0.21, 1.518),
    (INF, 1.6172, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11940599B2/table-13")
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
lens = build(ROWS, angle=8.633)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

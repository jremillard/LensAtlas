"""Camera lens, 6 elements, 11.89 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 6.4883

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-14.77751, 0.000616513, -0.0001022, 1.06e-07, 5.37e-08, -7.16e-09, 4.77e-10, 0.0),
    2: (0.0, 0.001057971, -0.0002778, 1.77e-05, -8.7e-07, 2.22e-08, 3e-10, 0.0),
    3: (9.981192, -0.001221668, -0.000116, 1.49e-05, -9.76e-07, 2.86e-08, 7.47e-11, 0.0),
    4: (-4.36996, -0.000905178, 5.043e-05, 3.67e-07, -2.16e-07, 6.32e-09, 5.66e-11, 0.0),
    5: (-5.040972, 0.000260241, -7.08e-05, 7.68e-06, -3.47e-07, 1.03e-08, -1.59e-10, 0.0),
    6: (-13.42125, -0.001954462, 0.0001266, -7.81e-06, 2.2e-07, -2.07e-09, 1.64e-11, 0.0),
    7: (-1.730793, -0.000992721, 6.701e-05, -2.35e-06, 3.47e-08, -9.51e-10, 3.41e-11, -2.3e-12),
    8: (-6.222496, 0.001496533, -0.0001122, 8.65e-06, -3.83e-07, 7.01e-09, 8.39e-11, -4.7e-12),
    9: (-2.085693, 0.002514296, -0.000277, 2.98e-05, -1.67e-06, 4.52e-08, -6.51e-10, 3.85e-15),
    10: (-5.536593, -0.000487966, -5.094e-05, 2.02e-05, -1.01e-06, 1.85e-08, -1.89e-10, 8.25e-13),
    11: (0.0, -0.002302029, -0.000274, 5.09e-05, -3.63e-06, 1.26e-07, -1.72e-09, -9.4e-13),
    12: (-8.788302, -0.00282851, 0.0001279, -4.4e-06, 8.29e-08, -7.83e-10, 2.41e-12, -1e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.927, 1.411, 1.85),  # 1
    (-249.9, 0.3, None),
    (17.968, 0.55, 1.64),
    (5.297, 0.611, None),
    (14.966, 2.77, 1.535),  # 5
    (-7.645, 0.1, None),
    (7.92, 1.37, 1.64),
    (5.19, 2.29, None),
    (-13.044, 1.49, 1.535),
    (-3.398, 0.15, None),  # 10
    (-50.21, 1.78, 1.535),
    (3.84, 1.01, None),
    (INF, 0.3, 1.5233),
    (INF, 0.4, None),
    (INF, 0.5, 1.5167),  # 15
    (INF, 1.2, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9594232B2/table-3")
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
lens = build(ROWS, angle=32.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

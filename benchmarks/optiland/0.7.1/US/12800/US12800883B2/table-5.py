"""Wide-angle lens, 7 elements, 4.342 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 2.12843

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-2.5474, -0.0078801, -0.0050649, 0.0078441, -0.0068856, 0.0034036, -0.00090337, 0.000111, -2.3393e-06, -4.3346e-07),
    5: (-69.924, -0.0060269, 0.0051905, -0.013157, 0.015778, -0.010188, 0.0038194, -0.00083388, 9.8514e-05, -4.8742e-06),
    15: (-6770.2, -0.01035, 0.0038277, -0.0023766, 0.00087103, -0.00020063, 2.9093e-05, -2.5753e-06, 1.2723e-07, -2.6902e-09),
    16: (-5.7982, 0.00018607, -0.001663, 0.00044608, -6.9673e-05, 5.9909e-06, -2.0766e-07, -6.1416e-09, 7.2531e-10, -1.6717e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -4.642, None),  # 1
    (31.713, 0.905, 1.5891),
    (2.979, 1.708, None),
    (-8.044, 1.058, 1.81),
    (-72.88, 0.971, None),  # 5
    (INF, 0.066, None),  # 6: stop
    (10.465, 1.132, 1.7725),
    (-9.011, 0.976, None),
    (25.627, 0.675, 1.5891),
    (-9.851, 0.162, None),  # 10
    (6.944, 2.723, 1.5639),
    (-3.733, 0.0, None),
    (-3.733, 0.514, 1.7847),
    (28.8, 1.457, None),
    (-63.939, 2.351, 1.5891),  # 15
    (-8.719, 0.124, None),
    (INF, 0.7, 1.5168),
    (INF, 2.385, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12800883B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=68.365)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

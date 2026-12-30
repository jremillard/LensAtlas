"""Miniature camera lens, 4 elements, 2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-16.582, 1.2561, -4.8663, 18.369, -64.015, 169.04, -292.53, 216.98),
    2: (-50.361, -0.022403, -1.2078, -4.6245, 129.99, -878.99, 2212.9, -1609.5),
    4: (45.554, -0.78682, -4.0308, 31.428, -187.69, 502.47, -501.8, 38.433),
    5: (95.839, 0.36672, -7.7105, 39.634, -125.69, 240.21, -251.65, 112.27),
    6: (-5.565, 1.3351, -9.88, 39.675, -90.875, 124.58, -95.036, 30.666),
    7: (-0.78689, 0.66534, -2.8042, 10.561, -29.32, 52.805, -46.914, 15.602),
    8: (-3.2194, -1.2187, 1.5968, -0.94038, -0.081316, 0.38278, -0.15816, 0.017932),
    9: (-3.2337, -0.72517, 1.1166, -1.1682, 0.78825, -0.33376, 0.079469, -0.0080072),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.118, 0.364, 1.5439),  # 1
    (4.518, 0.036, None),
    (INF, 0.315, None),  # 3: stop
    (-5.321, 0.235, 1.6422),
    (12.725, 0.06, None),  # 5
    (-1.738, 0.618, 1.5439),
    (-0.589, 0.03, None),
    (0.889, 0.289, 1.5439),
    (0.442, 0.296, None),
    (INF, 0.21, 1.5168),  # 10
    (INF, 0.514, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10739558B2/embodiment-2")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
lens = build(ROWS, angle=41.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

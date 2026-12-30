"""Miniature camera lens, 6 elements, 3.413 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.89611

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (7.663653, -0.0269435, -0.0152293, -0.000933469, 0.000579014, 0.0, 0.0),
    2: (-18.580645, 0.00306526, -0.018668, 0.00531079, 0.000428617, 0.0, 0.0),
    4: (-6.91172, 0.0156971, 0.0335863, -0.0169494, 0.00955222, 0.0, 0.0),
    5: (-6.557115, -0.0593648, -0.0364655, -0.00461949, -0.00996357, 0.0, 0.0),
    6: (4.636087, 0.00900158, -0.125058, 0.0183735, 0.00759744, 0.0, 0.0),
    7: (45.250384, 0.00437443, 0.0133138, 0.000768141, -0.0024254, 0.0, 0.0),
    8: (-20.811197, -0.0172116, 0.0147639, 0.00620169, -0.00460705, 0.0, 0.0),
    9: (4.997597, -0.0258806, -0.00585526, -0.000659853, 0.000135483, 0.0, 0.0),
    10: (-14.64254, 0.0303415, -0.00191324, -0.00544524, 0.000718489, 0.000603771, -0.000419498),
    11: (-3.544772, -0.0526438, 0.0221232, 0.00304269, 0.000256288, 0.000191385, -0.000208806),
    12: (-5.585119, -0.0768392, 0.0100661, 0.000926237, -0.000784977, 0.000195598, -1.66487e-05),
    13: (-4.296935, -0.0614201, 0.0141296, -0.00365526, 0.000161755, 4.75423e-05, -4.80748e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.50963, 0.568964, 1.565),  # 1
    (-3.51561, 0.05, None),
    (INF, 0.0, None),
    (2.01607, 0.3, 1.583),
    (1.54652, 0.398957, None),  # 5
    (-3.99377, 0.3, 1.607),
    (8.52472, 0.08416, None),
    (2.95353, 0.538632, 1.565),
    (9.03169, 0.349315, None),
    (-3.25208, 0.600074, 1.565),  # 10
    (-0.90371, 0.230119, None),
    (2.22779, 0.338893, 1.535),
    (0.7936, 0.7, None),
    (INF, 0.2, 1.517),
    (INF, 0.350082, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9411131B2/embodiment-2")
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
lens = build(ROWS, angle=35.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

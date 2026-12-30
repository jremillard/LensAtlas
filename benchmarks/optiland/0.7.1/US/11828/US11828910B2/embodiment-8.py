"""Wide-angle lens, 5 elements, 2.92 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    2: (-12.458, 0.12354, 0.15094, -2.7383, 10.529, -18.915, 12.95, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -0.16593, -0.30381, 1.0891, -3.13, 5.4809, -3.5793, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.2223, -0.5037, 0.23256, 0.34138, 2.1254, -2.4102, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (14.063, -0.011529, -0.67189, 1.2813, -1.4466, 1.3973, -0.61376, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.37376, 0.93812, -1.1749, 0.23908, 1.3551, -2.1557, 1.5587, -0.46266, 0.0, 0.0, 0.0, 0.0),
    8: (-12.885, -0.4623, -0.50189, 3.523, -9.5414, 15.664, -15.967, 9.798, -3.2804, 0.45603, 0.0, 0.0, 0.0),
    9: (-1.2787, 0.083945, -1.1212, 3.1104, -5.4948, 6.491, -5.2229, 2.8539, -1.0362, 0.23848, -0.031434, 0.001806, -1.6946e-06),
    10: (-1.0, 0.61823, -0.82248, 1.0972, -1.1378, 0.80423, -0.37674, 0.11514, -0.022064, 0.0024037, -0.0001134, 0.0, 0.0),
    11: (0.35039, -0.48727, 0.0046632, 0.7692, -1.141, 0.94478, -0.51294, 0.19004, -0.048337, 0.0083033, -0.00092027, 5.9389e-05, 0.0),
    12: (-4.3978, -0.35776, 0.38211, -0.26007, 0.1101, -0.02339, -0.0021399, 0.0031888, -0.0010671, 0.0001976, -2.1779e-05, 1.3392e-06, -3.5449e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.009, None),  # 1
    (1.987, 0.665, 1.545),
    (103.236, 0.08, None),
    (INF, 0.185, None),
    (8.922, 0.2, 1.686),  # 5
    (4.785, 0.203, None),
    (-40.233, 0.329, 1.566),
    (1.848, 0.113, None),
    (1.73, 0.563, 1.544),
    (-1.077, 0.293, None),  # 10
    (4.285, 0.338, 1.545),
    (0.747, 0.6, None),
    (INF, 0.21, 1.517),
    (INF, 0.222, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11828910B2/embodiment-8")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

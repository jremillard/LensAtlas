"""Miniature camera lens, 6 elements, 4.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.3752, 0.035062, 0.0025836, -0.010025, 0.011666, -0.0075596, 0.0024839, -0.000371, 0.0, 0.0),
    2: (0.0, -0.062598, 0.069543, -0.051609, 0.02127, -0.0047558, 0.0003684, 0.0, 0.0, 0.0),
    3: (-23.3258, -0.10126, 0.14665, -0.080903, -0.012489, 0.049618, -0.02774, 0.0052806, 0.0, 0.0),
    4: (-7.7694, -0.041522, 0.11124, -0.073124, 0.020966, 0.0045529, -0.0025443, 0.0, 0.0, 0.0),
    5: (0.0, -0.052038, 0.045535, -0.10904, 0.14903, -0.13042, 0.060242, -0.011401, 0.0, 0.0),
    6: (29.1525, -0.042844, -0.025741, 0.10332, -0.18961, 0.16486, -0.073624, 0.013407, 0.0, 0.0),
    7: (-89.9, -0.036811, -0.070893, 0.13852, -0.12861, 0.063406, -0.01679, 0.0017668, 0.0, 0.0),
    8: (0.0, -0.027841, -0.099891, 0.13121, -0.085679, 0.032309, -0.0065084, 0.00053567, 0.0, 0.0),
    9: (0.0, 0.095085, -0.13359, 0.084225, -0.041293, 0.014433, -0.0032403, 0.00043967, -3.2826e-05, 1.0365e-06),
    10: (0.0, 0.12645, -0.071915, 0.016964, -0.0013819, -0.00028987, 8.6281e-05, -8.2838e-06, 2.8418e-07, 0.0),
    11: (-6.1562, -0.14392, 0.063305, -0.02155, 0.0056783, -0.0010932, 0.00014625, -1.2659e-05, 6.2946e-07, -1.3565e-08),
    12: (-4.9221, -0.097032, 0.045486, -0.01846, 0.0050375, -0.00088237, 9.9799e-05, -7.1536e-06, 2.978e-07, -5.4837e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9703, 0.9131, 1.55),  # 1
    (9.5937, 0.12, None),
    (5.5063, 0.2491, 1.67),
    (2.9097, 0.3057, None),
    (7.1676, 0.4217, 1.55),  # 5
    (10.1055, 0.3211, None),
    (9.9832, 0.3528, 1.64),
    (13.7848, 0.4195, None),
    (7.3565, 0.7609, 1.55),
    (-14.07, 0.2133, None),  # 10
    (2.872, 0.5635, 1.56),
    (1.3885, 0.3139, None),
    (INF, 0.11, 1.52),
    (INF, 0.6353, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11960059B2/example-1-lens-table-8")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

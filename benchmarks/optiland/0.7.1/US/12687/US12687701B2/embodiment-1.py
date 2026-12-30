"""Wide-angle lens, 7 elements, 6.234 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 3.77818

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-26.508, 0.0073873, -0.00097626, 9.053e-05, -5.6111e-06, 2.1119e-07, -4.2039e-09, 3.1717e-11),
    3: (-33.244, 0.011392, -0.00079261, -3.9574e-05, 2.3133e-05, -2.9773e-06, 1.7494e-07, -3.9969e-09),
    13: (0.54548, 0.0012602, -9.1271e-05, 5.31e-06, -1.8663e-07, 4.4992e-09, -6.4473e-11, 3.4925e-13),
    14: (-4.0285, 0.001411, -4.9707e-05, -1.8127e-06, 3.0164e-07, -1.1068e-08, 1.6307e-10, -8.6158e-13),
    15: (-0.94302, -0.0070411, 0.00052464, -3.6688e-05, 1.7681e-06, -4.6739e-08, 5.5099e-10, -1.5478e-12),
    16: (-3.9032, -0.004143, 0.00040329, -3.0499e-05, 1.4832e-06, -3.7018e-08, 3.3935e-10, 6.4261e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -6.424, None),  # 1
    (-16.023, 0.7, 1.7738),
    (12.132, 2.61, None),
    (-5.645, 3.994, 1.497),
    (-7.421, -0.88, None),  # 5
    (INF, 0.947, None),  # 6: stop
    (13.942, 3.843, 1.6131),
    (-14.861, 2.623, None),
    (11.429, 5.7, 1.497),
    (-7.0, 0.0, None),  # 10
    (-7.0, 0.5, 1.7283),
    (19.0, 0.08, None),
    (22.062, 3.312, 1.5831),
    (-6.626, 0.08, None),
    (4.799, 0.919, 1.8514),  # 15
    (3.587, 3.2, None),
    (INF, 0.9, 1.5168),
    (INF, 1.425, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12687701B2/embodiment-1")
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
lens = build(ROWS, angle=50.845)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 5 elements, 1.758 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.761039

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-95.354, 0.63937, -1.3484, 6.8717, -30.421, 87.664, -154.66, 161.47, -91.94, 21.967),
    3: (10.168, 1.1689, -6.781, 71.708, -403.87, 805.84, 2677.5, -17855.0, 35717.0, -25618.0),
    5: (-9.8643, 0.493, -29.779, 814.83, -13446.0, 138050.0, -895920.0, 3583500.0, -8092000.0, 7912300.0),
    6: (-0.96775, -0.51095, -1.2642, 51.412, -748.78, 5702.0, -25516.0, 67135.0, -96299.0, 57987.0),
    7: (4.1093, -0.43103, -0.56752, -7.079, 94.055, -460.03, 1192.5, -1733.3, 1318.4, -401.54),
    8: (-9.1867, 0.21047, -2.8254, 9.6101, -13.478, -4.3034, 42.712, -61.814, 39.621, -9.8614),
    9: (-43.544, 0.24549, -0.2319, -3.0298, 12.896, -19.244, 7.1129, 11.599, -13.431, 4.1635),
    10: (-0.94902, 0.68079, -0.094474, -5.7266, 20.776, -37.72, 39.98, -24.193, 7.4674, -0.85878),
    11: (-72.192, 0.37437, -1.5458, 1.9655, -0.56871, -1.4397, 1.9418, -1.0779, 0.28969, -0.030808),
    12: (-6.1137, 0.022724, -0.44406, 0.76607, -0.71478, 0.41012, -0.14913, 0.033625, -0.0043013, 0.00023891),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.643, None),  # 1
    (12.191, 0.26, 1.5444),
    (2.278, 0.383, None),
    (INF, 0.015, None),  # 4: stop
    (4.503, 0.494, 1.5444),  # 5
    (-1.644, 0.229, None),
    (2.745, 0.203, 1.67),
    (2.192, 0.178, None),
    (-2.625, 0.709, 1.5444),
    (-0.636, 0.047, None),  # 10
    (2.041, 0.493, 1.67),
    (0.658, 0.499, None),
    (INF, 0.21, 1.5168),
    (INF, 0.271, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11782246B2/embodiment-1")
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
lens = build(ROWS, angle=55.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

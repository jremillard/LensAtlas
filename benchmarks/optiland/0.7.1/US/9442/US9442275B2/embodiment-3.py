"""Miniature camera lens, 6 elements, 4.567 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 2.53722

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.688613, -0.0109361, 0.00349234, -0.00283966, 0.00198391, 0.0, 0.0),
    3: (-19.915022, 0.00983843, 0.00628308, 0.00353996, 0.000567911, 0.0, 0.0),
    5: (-13.44476, 0.0220904, 0.00532584, 0.0052828, -0.000947909, 0.0, 0.0),
    6: (7.106845, -0.0148147, -0.000906469, -0.00270656, -8.02943e-05, 0.0, 0.0),
    7: (-40.457117, -0.0283855, 0.00122031, -0.00470092, 0.000565341, 0.0, 0.0),
    8: (1.183058, -0.00469319, 0.0117297, 0.00356253, -0.000270168, 0.0, 0.0),
    9: (-49.998983, -0.0468223, -0.012752, 0.0153523, -0.00314722, 0.0, 0.0),
    10: (-49.998565, -0.0367367, -0.0241578, 0.000323851, 0.00345202, 0.0, 0.0),
    11: (-9.182223, -0.0157972, -0.00489652, -0.0119851, -0.000766093, 0.00439237, -0.000888106),
    12: (-2.455477, -0.019363, -0.00175618, -0.00049876, 5.81798e-05, 2.77543e-05, 8.31965e-07),
    13: (-8.067073, -0.0569836, 0.00456807, 0.000569979, -5.99545e-05, -1.99383e-05, 1.16609e-06),
    14: (-15.880321, -0.0171781, 0.00115717, -5.45157e-05, -2.63177e-06, 7.42974e-08, -2.69447e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.40716, None),  # 1
    (2.27307, 0.394773, 1.565),
    (4.65508, 0.01239, None),
    (INF, 0.124577, None),  # 4: stop
    (3.59593, 0.453114, 1.514),  # 5
    (5.6749, 0.397828, None),
    (-5.77552, 0.200007, 1.65),
    (-18.0473, 0.119083, None),
    (5.72257, 0.328248, 1.53),
    (8.57553, 0.243133, None),  # 10
    (-10.1296, 1.316284, 1.565),
    (-1.90329, 1.082655, None),
    (-3.38047, 0.485365, 1.54),
    (3.41628, 0.4, None),
    (INF, 0.2, 1.517),  # 15
    (INF, 0.231045, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9442275B2/embodiment-3")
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
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=40.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

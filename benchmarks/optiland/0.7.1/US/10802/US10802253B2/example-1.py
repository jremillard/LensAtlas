"""Wide-angle lens, 6 elements, 2.67 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.21972

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.56921, 0.1908556, -0.1564168, 0.1043197, -0.04681788, 0.01262595, -0.001767654, 8.89725e-05),
    2: (0.0, 0.2367463, -0.2655881, 0.2498972, -0.1662623, 0.06922595, -0.01586973, 0.001504538),
    3: (0.0, -0.09570454, -0.2868712, 0.4316098, -0.8396602, 0.9470486, -0.4363544, 0.03376562),
    4: (0.0, -0.168074, -0.05126168, 0.6789455, -4.202887, 14.12197, -23.05579, 18.14219),
    6: (0.0, -0.02376226, 0.08790147, -0.7331799, 1.997164, -4.489499, 8.259229, -7.105242),
    7: (-0.4849741, -0.1647497, -0.02316727, -0.2691108, 1.426761, -3.949564, 4.836672, -2.044674),
    8: (0.0, -0.8536148, 2.233451, -6.766883, 18.57948, -28.86995, 23.02944, -7.36979),
    9: (-20.89906, -0.4113036, 0.71498, -3.248501, 7.474513, -7.919627, 4.023808, -0.8006114),
    10: (0.0, 1.132747, -2.653945, 3.793494, -3.491914, 2.161844, -0.8210451, 0.1400137),
    11: (0.0, -0.2270134, 1.275522, -2.027356, 1.659992, -0.7094939, 0.1441717, -0.009630467),
    12: (-15.88819, -0.03998492, -0.1089163, 0.1270213, -0.06818793, 0.02018252, -0.003149637, 0.0002015773),
    13: (-0.8126016, -0.2214474, 0.0946531, -0.03342639, 0.008368758, -0.001381228, 0.0001300845, -5.202592e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.2359, 0.3689, 1.639),  # 1
    (-4.9581, 0.1897, None),
    (1.1519, 0.3032, 1.661),
    (1.03, 0.3566, None),
    (INF, 0.0736, None),  # 5
    (3.1743, 0.6012, 1.544),
    (-1.6683, 0.4407, None),
    (-1.2266, 0.3, 1.661),
    (-2.7533, 0.0228, None),
    (-1.4147, 0.4493, 1.535),  # 10
    (-1.5033, 0.0487, None),
    (1.3287, 0.9679, 1.614),
    (1.5009, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.4425, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10802253B2/example-1")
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
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

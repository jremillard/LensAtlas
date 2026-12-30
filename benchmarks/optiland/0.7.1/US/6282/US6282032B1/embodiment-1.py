"""Zoom lens, 31 elements, 1 to 18.5 mm, f/1.54 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 37
EPD = 0.05  # no value depends on it

POSITIONS = {  # d17, d26, d36, d56
    1: (0.73, 20.68, 0.3, 1.471223),
    2: (10.45, 8.74, 2.51, 1.475968),
    3: (14.66, 0.61, 6.44, 1.427727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 8.279e-05, 5.452e-06, -3.901e-07, 1.102e-08),
}  # fmt: skip


def rows(d17, d26, d36, d56):
    """Surfaces 1 to 56: radius, thickness, index."""
    return [
        (49.862, 0.65, 1.77621),  # 1
        (13.762, 4.88, None),
        (-23.059, 0.63, 1.77621),
        (-188.695, 0.02, None),
        (32.949, 1.29, 1.72311),  # 5
        (71.051, 1.33, None),
        (-190.95, 2.06, 1.49845),
        (-21.373, 0.03, None),
        (-107.821, 0.61, 1.81265),
        (41.415, 1.82, 1.49845),  # 10
        (-45.551, 4.83, None),
        (94.551, 2.46, 1.49845),
        (-24.866, 0.02, None),
        (30.491, 1.8, 1.49845),
        (-219.481, 0.02, None),  # 15
        (17.523, 1.35, 1.62286),
        (33.921, d17, None),
        (12.322, 0.21, 1.88815),
        (6.368, 0.84, None),
        (-45.305, 0.21, 1.77621),  # 20
        (15.856, 0.84, None),
        (-7.545, 0.21, 1.77621),
        (-103.127, 1.15, 1.81643),
        (-5.535, 0.1, None),
        (-5.196, 0.21, 1.82017),  # 25
        (-41.145, d26, None),
        (-113.693, 0.7, 1.50014),
        (-14.2, 0.03, None),
        (37.596, 0.35, 1.65223),
        (8.47, 1.81, 1.59143),  # 30
        (-21.519, 0.03, None),
        (24.657, 1.26, 1.60548),
        (-15.546, 0.35, 1.85501),
        (-34.178, 0.03, None),
        (18.179, 1.22, 1.48915),  # 35
        (-22.489, d36, None),
        (INF, 0.49, None),
        (-7.463, 0.21, 1.73234),
        (5.356, 0.67, 1.85504),
        (11.39, 0.9, None),  # 40
        (-5.245, 0.25, 1.75844),
        (17.504, 1.22, 1.73429),
        (-5.102, 3.13, None),
        (-26.094, 0.25, 1.75844),
        (4.42, 1.51, 1.55098),  # 45
        (-6.168, 0.03, None),
        (15.986, 0.25, 1.83932),
        (4.258, 1.08, 1.48915),
        (-27.005, 0.03, None),
        (20.349, 1.18, 1.49845),  # 50
        (-4.514, 0.25, 1.81264),
        (-19.461, 0.07, None),
        (12.24, 1.22, 1.48915),
        (-5.24, 0.69, None),
        (INF, 6.94, 1.51825),  # 55
        (INF, d56, None),  # 56
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6282032B1/embodiment-1")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

"""Miniature camera lens, 4 elements, 4.235 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.93338

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2834, 0.0042598, 0.008039, 0.0056871, -0.057764, 0.13728, -0.13709, 0.053122),
    3: (0.986, -0.0037293, 0.080358, -0.38353, 1.0679, -1.599, 1.2262, -0.35924),
    4: (0.4442, 0.015146, -0.045397, 0.34813, -0.30285, -0.12592, 0.63794, -0.089105),
    5: (-0.9566, -0.029946, 0.046317, -0.29061, 0.60316, 0.10664, -1.5035, 1.1364),
    6: (-1.4837, -0.47103, -0.42993, 0.8679, -3.81, 5.7919, -5.6836, 1.9258),
    7: (-15.6568, -0.3057, 0.11354, -0.31033, 0.74215, -0.65304, 0.48934, -0.16184),
    8: (-86.2082, -0.3267, 0.33255, -0.26684, 0.060235, 0.054947, -0.033164, 0.0051649),
    9: (-58.6017, -0.31214, 0.32685, -0.31111, 0.1868, -0.070249, 0.014816, -0.0013134),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2437, 0.4367, 1.537),  # 1
    (INF, 0.1518, 1.537),  # 2: stop
    (2.9347, 0.4656, None),
    (1.96, 0.3478, 1.537),
    (2.1089, 0.4092, None),  # 5
    (-7.2764, 0.23, 1.622),
    (20.0673, 0.844, None),
    (-6.7138, 0.3473, 1.622),
    (7.8582, 0.1369, None),
    (INF, 0.21, 1.517),  # 10
    (INF, 0.4008, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10921557B2/table-2")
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
lens = build(ROWS, angle=23.929)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

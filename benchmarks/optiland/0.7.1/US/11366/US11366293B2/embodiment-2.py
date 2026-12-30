"""Wide-angle lens, 4 elements, 1.216 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.552727

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-13.698, 0.42995, -0.34982, 0.71382, -1.2629, 1.7259, -1.1741, 0.29074),
    3: (-21.149, 13.827, -214.15, 3302.1, -32973.0, 208050.0, -698480.0, 933580.0),
    5: (-104.01, 1.1279, -8.7882, 111.43, -664.65, 444.47, 8837.3, -20164.0),
    6: (-55.171, -10.046, 79.565, -511.95, 2226.7, -5998.6, 8898.1, -5450.5),
    7: (-6.6483, -1.6826, 7.2401, -32.011, 101.51, -190.14, 176.55, -61.788),
    8: (-0.97475, 5.0668, -35.681, 161.42, -467.31, 825.05, -816.34, 349.38),
    9: (-3.3038, -1.549, 6.6562, -13.361, 13.689, -25.311, 47.988, -28.755),
    10: (-4.2379, -0.41328, 1.8587, -2.4766, 0.79714, 1.0163, -0.97743, 0.25158),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.772, None),  # 1
    (1.747, 0.615, 1.67),
    (0.558, 0.157, None),
    (INF, 0.005, None),  # 4: stop
    (2.425, 0.778, 1.5444),  # 5
    (0.808, 0.04, None),
    (0.342, 0.65, 1.5444),
    (-0.489, 0.148, None),
    (-0.295, 0.657, 1.67),
    (-0.664, 0.3, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.24, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11366293B2/embodiment-2")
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
lens = build(ROWS, angle=51.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

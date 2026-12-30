"""Camera lens, 10 elements, 36 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d8, d17
    1: (3.60003, 7.40434, 7.75179, 38.02909),
    2: (3.58999, 6.32841, 7.55812, 39.29868),
    3: (3.54236, 1.1551, 6.62693, 45.40319),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (194.0, -2.0873e-07, -1.2426e-05, 0.0, 2.7998e-09, 0.0, -5.1736e-11, 0.0, 1.7973e-13, 0.0, -8.9748e-17),
}  # fmt: skip


def rows(d5, d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (115.1525, 2.0, 1.816),  # 1
        (31.1674, 9.0, None),
        (-215.844, 15.85, 1.5168),
        (38.1486, 10.5, 1.816),
        (-101.0097, d5, None),  # 5
        (39.4576, 10.3, 1.882997),
        (-52.1142, 2.0, 1.71736),
        (42.9666, d8, None),
        (INF, 5.0, None),
        (-28.2121, 2.3, 1.72825),  # 10
        (233.7456, 1.6, None),
        (-224.2964, 2.5, 1.7433),
        (-1000.0, 5.5, 1.6968),
        (-38.4371, 0.1, None),
        (309.0744, 1.8, 1.57501),  # 15
        (53.875, 9.5, 1.603001),
        (-30.9322, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7663816B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=31.53)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

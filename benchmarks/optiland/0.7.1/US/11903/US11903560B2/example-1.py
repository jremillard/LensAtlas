"""Endoscope objective, 10 elements, 0.9941 mm, f/4.45, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d7, d9
    1: (0.0994056, 0.3327, 1.2561),
    2: (0.0963085, 1.0978, 0.4911),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.3067, 1.88815),  # 1
        (1.1919, 0.5784, None),
        (INF, 0.2629, 1.523),
        (INF, 0.2717, None),
        (-2.1185, 0.2805, 1.88815),  # 5
        (3.1475, 0.7733, 1.85504),
        (-2.9912, d7, None),
        (1.5011, 0.6092, 1.48915),
        (1.8088, d9, None),
        (3.2167, 0.79, 1.55098),  # 10
        (-1.2143, 0.2805, 1.83945),
        (-4.6985, 0.0088, None),
        (INF, 0.0263, None),
        (4.0633, 0.2805, 1.59667),
        (2.949, 0.1552, None),  # 15
        (INF, 0.6995, 1.48915),
        (-1.4477, 0.2805, 1.97189),
        (-2.0892, 0.0857, None),
        (9.0328, 0.4807, 1.75844),
        (-7.0245, 0.3194, None),  # 20
        (INF, 0.1753, 1.51825),
        (INF, 0.1516, 1.51825),
        (INF, 0.1928, None),
        (INF, 5.1902, 1.64129),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11903560B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd, angle=80.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, angle=79.8)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))

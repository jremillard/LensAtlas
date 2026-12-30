"""Endoscope objective, 10 elements, 0.9441 mm, f/4.27, two focus positions. Optiland 0.7.1.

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
    1: (0.0944102, 0.2743, 0.8169),
    2: (0.0920499, 0.6204, 0.4708),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (15.4934, 0.3067, 1.88815),  # 1
        (1.0334, 0.6223, None),
        (INF, 0.2629, 1.523),
        (INF, 0.2279, None),
        (-2.1616, 0.2805, 1.88815),  # 5
        (1.6293, 0.7353, 1.85504),
        (-4.3089, d7, None),
        (1.2585, 0.6138, 1.48915),
        (1.7264, d9, None),
        (2.6012, 0.75, 1.55098),  # 10
        (-0.923, 0.2805, 1.83945),
        (-4.488, 0.0088, None),
        (INF, 0.0263, None),
        (2.4949, 0.2805, 1.59667),
        (2.1237, 0.1501, None),  # 15
        (13.2768, 0.9006, 1.48915),
        (-1.3281, 0.2805, 1.97189),
        (-1.9322, 0.0805, None),
        (17.3989, 0.4762, 1.75844),
        (-5.1127, 0.2854, None),  # 20
        (INF, 0.1753, 1.51825),
        (INF, 0.1516, 1.51825),
        (INF, 0.1928, None),
        (INF, 5.1902, 1.64129),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11903560B2/example-2")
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
lens = build(table, epd=epd, angle=80.0)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))

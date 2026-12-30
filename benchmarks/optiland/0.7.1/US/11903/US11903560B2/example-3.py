"""Endoscope objective, 10 elements, 0.9947 mm, f/4.52, two focus positions. Optiland 0.7.1.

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
    1: (0.0994749, 0.1846, 1.0867),
    2: (0.0958176, 0.8664, 0.3905),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.2453, 1.88815),  # 1
        (1.1884, 0.5341, None),
        (INF, 0.2629, 1.523),
        (INF, 0.2717, None),
        (-2.5043, 0.2805, 1.88815),  # 5
        (1.5899, 0.7325, 1.85504),
        (-3.5377, d7, None),
        (1.3944, 0.6181, 1.48915),
        (1.8293, d9, None),
        (7.7068, 0.8528, 1.55098),  # 10
        (-0.8775, 0.3067, 2.01169),
        (-1.6289, 0.0213, None),
        (INF, 0.018, None),
        (-19.4973, 0.2805, 1.59667),
        (6.9441, 0.1011, None),  # 15
        (INF, 0.9144, 1.48915),
        (-1.7532, 0.2805, 1.97189),
        (-2.1584, 0.0779, None),
        (23.2447, 0.4121, 1.75844),
        (-8.1625, 0.3194, None),  # 20
        (INF, 0.1753, 1.51825),
        (INF, 0.1516, 1.51825),
        (INF, 0.1928, None),
        (INF, 5.1902, 1.64129),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11903560B2/example-3")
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
lens = build(table, epd=epd, angle=80.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, angle=80.1)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))

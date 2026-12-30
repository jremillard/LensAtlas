"""Endoscope objective, 10 elements, 0.9908 mm, f/4.37, two focus positions. Optiland 0.7.1.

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
    1: (0.0990793, 0.1835, 1.0822),
    2: (0.0956787, 0.8572, 0.3932),
}


def rows(d7, d9):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.3067, 1.88815),  # 1
        (1.1773, 0.5418, None),
        (INF, 0.2629, 1.523),
        (INF, 0.2717, None),
        (-2.2401, 0.2805, 1.88815),  # 5
        (2.3995, 0.7312, 1.85504),
        (-3.2507, d7, None),
        (1.3965, 0.6212, 1.48915),
        (1.811, d9, None),
        (5.2485, 0.8963, 1.55098),  # 10
        (-0.8874, 0.2805, 1.83945),
        (-2.1995, 0.0166, None),
        (INF, 0.0667, None),
        (-28.6586, 0.2805, 1.59667),
        (7.5342, 0.0679, None),  # 15
        (INF, 0.8488, 1.48915),
        (-1.2219, 0.2805, 1.97189),
        (-1.6691, 0.0689, None),
        (21.8432, 0.3939, 1.75844),
        (-8.8864, 0.3194, None),  # 20
        (INF, 0.1753, 1.51825),
        (INF, 0.1516, 1.51825),
        (INF, 0.1928, None),
        (INF, 5.1902, 1.64129),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11903560B2/example-4")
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
lens = build(table, epd=epd, angle=79.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, angle=80.1)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))

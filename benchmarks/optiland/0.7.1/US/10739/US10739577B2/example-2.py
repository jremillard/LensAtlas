"""Endoscope objective, 7 elements, 0.615 mm, f/2.98, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d11
    1: (0.0614924, 0.1628, 0.6289),
    2: (0.0631439, 0.3078, 0.4839),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2297, 1.88815),  # 1
        (0.8044, 0.9483, None),
        (INF, 0.3829, 1.523),
        (INF, 0.1471, None),
        (-3.7942, 1.2817, 1.48915),  # 5
        (-1.5278, 0.0296, None),
        (1.7274, 0.3787, 1.65222),
        (7.5054, 0.0191, None),
        (INF, d9, None),
        (2.1671, 0.2872, 1.58482),  # 10
        (1.0977, d11, None),
        (1.9205, 0.8807, 1.73234),
        (-1.2825, 0.2872, 1.93429),
        (INF, 0.343, None),
        (3.8561, 0.6595, 1.88815),  # 15
        (-3.8561, 0.284, None),
        (INF, 0.4786, 1.51825),
        (INF, 0.01, 1.515),
        (INF, 0.34, 1.507),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10739577B2/example-2")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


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
lens = build(table, epd=epd, angle=80.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=72.0)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))

"""Endoscope objective, 9 elements, 1.064 mm, f/3.92, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d12, d14
    1: (0.106363, 0.115, 0.0333, 1.5),
    2: (0.130915, 0.502, 0.7842, 0.3621),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.38, 1.88815),  # 1
        (1.1477, 1.498, None),
        (INF, 0.5, 1.51825),
        (INF, 0.606, None),
        (-6.4863, 2.0, 1.77621),  # 5
        (-1.5836, 0.45, 1.59911),
        (-4.0682, 0.02, None),
        (5.5995, 0.717, 1.59667),
        (-7.9918, d9, None),
        (-6.4172, 0.24, 1.51977),  # 10
        (-34.2554, 0.02, None),
        (INF, d12, None),
        (11.9362, 0.3, 1.59667),
        (2.3063, d14, None),
        (4.2276, 0.638, 1.77621),  # 15
        (11.0452, 0.215, None),
        (3.4879, 1.85, 1.48915),
        (-1.7623, 0.478, 1.93429),
        (-3.0209, 0.391, None),
        (INF, 0.5, 1.51825),  # 20
        (INF, 2.229, None),
        (INF, 0.8, 1.88815),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-3")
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
lens = build(table, epd=epd, angle=76.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

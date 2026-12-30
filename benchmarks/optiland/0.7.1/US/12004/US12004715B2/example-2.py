"""Endoscope objective, 10 elements, 1.174 mm, f/4.92, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d10, d12, d15
    1: (0.117434, 0.16, 0.02, 0.6962),
    2: (0.124191, 0.3448, 0.2955, 0.2359),
}


def rows(d10, d12, d15):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.385, 1.88815),  # 1
        (1.4871, 2.377, None),
        (INF, 0.5, 1.49557),
        (INF, 0.606, None),
        (-43.4711, 2.0, 1.77621),  # 5
        (-1.9369, 0.447, 1.59911),
        (-10.2589, 0.02, None),
        (2.7843, 0.717, 1.59667),
        (-27.1989, 0.406, None),
        (INF, d10, None),  # 10
        (-4.6572, 0.24, 1.51977),
        (-34.2554, d12, None),
        (4.3339, 0.18, 1.70442),
        (1.4414, 0.478, 1.48915),
        (2.1269, d15, None),  # 15
        (2.6219, 0.638, 1.77621),
        (-6.8528, 0.606, None),
        (-3.6963, 0.874, 1.69979),
        (-1.7059, 0.478, 1.93429),
        (-3.3679, 0.2, None),  # 20
        (INF, 0.45, 1.51825),
        (INF, 0.821, None),
        (INF, 0.55, 1.88815),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-2")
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
lens = build(table, epd=epd, angle=60.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

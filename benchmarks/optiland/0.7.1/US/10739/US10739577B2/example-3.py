"""Endoscope objective, 7 elements, 0.626 mm, f/3, two focus positions. Optiland 0.7.1.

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
    1: (0.0626172, 0.1626, 0.6268),
    2: (0.0643452, 0.4829, 0.3065),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2297, 1.88815),  # 1
        (0.8041, 0.5253, None),
        (INF, 0.3828, 1.523),
        (INF, 0.3176, None),
        (-1.8502, 1.2432, 1.48915),  # 5
        (-1.5727, 0.0296, None),
        (1.9414, 0.4374, 1.65222),
        (INF, 0.0191, None),
        (INF, d9, None),
        (1.8021, 0.2871, 1.51977),  # 10
        (1.1652, d11, None),
        (2.932, 0.8614, 1.77621),
        (-1.2343, 0.2871, 1.93429),
        (INF, 0.3254, None),
        (1.6266, 0.689, 1.70042),  # 15
        (-882.1583, 0.3437, None),
        (INF, 0.4785, 1.51825),
        (INF, 0.0096, 1.515),
        (INF, 0.3349, 1.507),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10739577B2/example-3")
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
lens = build(table, epd=epd, angle=79.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=70.3)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))

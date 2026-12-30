"""Endoscope objective, 10 elements, 0.937 mm, f/3.15, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d11, d14
    1: (0.0936801, 0.2036, 0.02, 1.7759),
    2: (0.102383, 0.3402, 0.526, 1.1333),
}


def rows(d9, d11, d14):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.38, 1.88815),  # 1
        (1.2649, 1.323, None),
        (-3.4997, 0.797, 1.51825),
        (-1.6811, 0.126, None),
        (-1.9395, 0.542, 1.72733),  # 5
        (19.3591, 1.036, 1.77621),
        (-2.5749, 0.02, None),
        (2.6839, 0.718, 1.59667),
        (-10.7355, d9, None),
        (-3.7069, 0.286, 1.75453),  # 10
        (-9.7789, d11, None),
        (INF, 0.02, None),
        (2.9773, 0.285, 1.73429),
        (1.7166, d14, None),
        (5.7655, 0.76, 1.77621),  # 15
        (-3.1662, 0.032, None),
        (6.5961, 1.054, 1.69979),
        (-1.7956, 0.478, 1.97189),
        (-35.2137, 0.157, None),
        (INF, 0.32, 1.51825),  # 20
        (INF, 0.5, None),
        (INF, 0.88, 1.51825),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-4")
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
lens = build(table, epd=epd, angle=77.65)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

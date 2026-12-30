"""Endoscope objective, 11 elements, 1.089 mm, f/3.56, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d9, d13, d16
    1: (0.108869, 0.15, 0.0212, 0.9745),
    2: (0.115691, 0.3633, 0.618, 0.1644),
}


def rows(d9, d13, d16):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.383, 1.88815),  # 1
        (1.226, 1.379, None),
        (INF, 0.35, 1.88815),
        (INF, 0.48, None),
        (-8.7232, 1.6, 1.77621),  # 5
        (-2.5072, 0.32, 1.58482),
        (-3.527, 0.02, None),
        (5.4575, 0.717, 1.59667),
        (-4.8801, d9, None),
        (-5.2079, 0.3, 1.51825),  # 10
        (-4.7433, 0.24, 1.51977),
        (-34.2554, 0.1, None),
        (INF, d13, None),
        (8.7235, 0.3, 1.59667),
        (1.1844, 0.65, 1.49846),  # 15
        (4.1376, d16, None),
        (2.9597, 0.638, 1.77621),
        (-7.5247, 0.239, None),
        (10.464, 1.0, 1.48915),
        (-2.5938, 0.35, 1.93429),  # 20
        (-21.5658, 0.15, None),
        (INF, 0.55, 1.51825),
        (INF, 0.596, None),
        (INF, 0.8, 1.88815),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12004715B2/example-5")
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
lens = build(table, epd=epd, angle=67.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

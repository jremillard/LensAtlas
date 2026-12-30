"""Zoom lens, 6 elements, 6.15 to 17.5 mm, f/4.06 to 6.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d6, d11
    1: (1.51478, 8.7411, 0.3, 1.7327),
    2: (2.18182, 3.6951, 0.6481, 6.4305),
    3: (2.90216, 1.35, 1.2179, 8.2059),
}


def rows(d2, d6, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-98.6373, 0.8, 1.62286),  # 1
        (5.8183, d2, None),
        (9.942, 1.1, 1.74794),
        (-14.0696, 0.1, None),
        (3.4819, 1.3, 1.48914),  # 5
        (30.2893, d6, None),
        (INF, 1.0, None),
        (-9.5762, 0.8, 1.85504),
        (2.9353, 1.6, None),
        (20.7127, 1.5, 1.51872),  # 10
        (-6.1187, d11, None),
        (202.5966, 1.9, 1.65223),
        (-8.0173, 0.5, None),
        (INF, 3.05, 1.51872),
        (INF, 1.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5999329A/embodiment-2")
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
    return value(lens.paraxial.f2())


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
lens = build(table, epd=epd, angle=26.86)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

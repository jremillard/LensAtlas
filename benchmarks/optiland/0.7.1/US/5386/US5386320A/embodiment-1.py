"""Zoom lens, 13 elements, 21 to 35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d14, d26
    1: (7.5, 1.688, 21.752, 36.988664),
    2: (9.67857, 3.97, 10.126, 44.580935),
    3: (12.5, 2.073, 4.533, 53.96169),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (86.4444, 3.8, 1.883),  # 1
        (180.1639, 0.1, None),
        (46.6046, 1.7, 1.7865),
        (19.8283, 7.0361, None),
        (46.5702, 1.7, 1.863),  # 5
        (20.952, 2.313, None),
        (25.0733, 2.4115, 1.56907),
        (33.293, d8, None),
        (66.386, 1.7, 1.6968),
        (32.0205, 3.2307, None),  # 10
        (-1267.2628, 1.7, 1.755),
        (78.0329, 1.7763, None),
        (34.5004, 6.1221, 1.74),
        (170.7882, d14, None),
        (INF, 1.0, None),  # 15
        (120.5823, 3.2337, 1.6583),
        (-56.8606, 0.1, None),
        (24.0524, 8.4569, 1.58313),
        (-485.3604, 1.7654, None),
        (-62.6992, 10.2366, 1.874),  # 20
        (27.4026, 1.5978, None),
        (107.1156, 3.39, 1.603),
        (-31.7322, 0.1, None),
        (245.6256, 5.0149, 1.60311),
        (-18.1913, 1.2, 1.834),  # 25
        (-41.4847, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5386320A/embodiment-1")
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
lens = build(table, epd=epd, angle=46.9)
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

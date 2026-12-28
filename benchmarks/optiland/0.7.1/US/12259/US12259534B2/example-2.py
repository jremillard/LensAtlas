"""US12259534B2/example-2: zoom lens, 21 elements, 103.04 to 489.97 mm, f/4.6 to 7.2. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d29, d31, d36
    1: (103.04, 4.6, 11.86, 1.0, 35.44, 9.27, 14.92, 13.13, 17.29, 34.85, 14.98),
    2: (198.65, 5.2, 6.22, 50.12, 23.54, 14.63, 9.56, 10.67, 19.75, 22.78, 38.95),
    3: (489.97, 7.2, 2.53, 101.0, 0.48, 23.48, 0.72, 1.15, 29.28, 1.99, 82.8),
}


def rows(d5, d10, d16, d19, d26, d29, d31, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (130.951, 6.78, (1.43875, 94.7)),  # 1
        (5156.894, 0.2, None),
        (132.263, 2.0, (1.6134, 44.3)),
        (69.599, 9.09, (1.43875, 94.7)),
        (524.473, d5, None),  # 5
        (261.347, 1.5, (1.59282, 68.6)),
        (70.88, 3.69, None),
        (-97.743, 1.5, (1.497, 81.5)),
        (60.846, 2.73, (1.72047, 34.7)),
        (138.808, d10, None),  # 10
        (55.392, 4.94, (1.497, 81.5)),
        (-204.607, 0.1, None),
        (50.366, 3.47, (1.75211, 25.1)),
        (458.842, 1.0, (2.0509, 26.9)),
        (61.423, 3.25, None),  # 15
        (INF, d16, None),  # 16: stop
        (-47.182, 1.1, (1.834, 37.2)),
        (80.0, 3.48, (1.85025, 30.1)),
        (-138.294, d19, None),
        (-221.431, 3.92, (1.69895, 30.1)),  # 20
        (-42.4, 0.1, None),
        (108.557, 5.41, (1.497, 81.5)),
        (-39.324, 1.0, (2.0509, 26.9)),
        (-159.423, 0.1, None),
        (46.337, 3.43, (1.497, 81.5)),  # 25
        (INF, d26, None),
        (-518.107, 1.5, (1.53172, 48.8)),
        (-135.94, 1.2, (1.618, 63.4)),
        (41.451, d29, None),
        (105.992, 3.7, (1.51742, 52.4)),  # 30
        (-89.325, d31, None),
        (-187.453, 1.4, (1.59282, 68.6)),
        (66.735, 5.91, None),
        (-41.898, 1.4, (1.497, 81.5)),
        (256.102, 4.27, (1.72047, 34.7)),  # 35
        (-77.338, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12259534B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

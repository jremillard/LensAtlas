"""US12259534B2/example-5: zoom lens, 13 elements, 49.72 to 242.97 mm, f/4.5 to 7.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d5, d8, d11, d14, d19, d23
    1: (49.72, 4.5, 15.36, 2.02, 2.57, 21.59, 2.66, 17.81, 22.52, 20.72),
    2: (153.03, 6.8, 5.1, 51.34, 4.77, 3.53, 21.8, 8.32, 11.16, 38.3),
    3: (242.97, 7.1, 3.22, 67.0, 2.02, 1.92, 25.14, 1.62, 1.95, 55.23),
}


def rows(d3, d5, d8, d11, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (57.496, 1.2, (1.8515, 40.8)),  # 1
        (40.223, 6.14, (1.497, 81.5)),
        (-457.189, d3, None),
        (79.212, 1.0, (2.001, 29.1)),
        (40.897, d5, None),  # 5
        (-44.478, 1.0, (1.7725, 49.6)),
        (300.87, 2.02, (1.85478, 24.8)),
        (-78.566, d8, None),
        (39.166, 2.86, (1.48749, 70.2)),
        (-265.887, 0.5, None),  # 10
        (INF, d11, None),  # 11: stop
        (-29.254, 0.8, (1.618, 63.4)),
        (61.405, 1.67, (1.85478, 24.8)),
        (-243.699, d14, None),
        (222.427, 0.8, (2.0509, 26.9)),  # 15
        (30.476, 5.19, (1.59282, 68.6)),
        (-35.498, 0.33, None),
        (31.929, 4.57, (1.51633, 64.1)),
        (-86.557, d19, None),
        (-92.521, 2.49, (1.85478, 24.8)),  # 20
        (-34.205, 3.4, None),
        (-27.375, 1.0, (1.7725, 49.6)),
        (39.674, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12259534B2/example-5")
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

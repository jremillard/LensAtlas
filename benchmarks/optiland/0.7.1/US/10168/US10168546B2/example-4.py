"""US10168546B2/example-4: zoom lens, 24 elements, 8.5 to 153 mm, f/1.9 to 2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d15, d22, d25, d29
    1: (8.5, 1.9, 32.91, 1.61, 42.34, 9.89, 20.9),
    2: (32.2, 1.9, 9.69, 33.31, 6.39, 15.49, 19.56),
    3: (153.0, 2.69, 2.06, 49.42, 7.22, 3.15, 14.96),
}


def rows(d15, d22, d25, d29):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (-168.583, 3.12, (1.834, 37.2)),  # 1
        (213.332, 12.15, None),
        (410.271, 2.6, (1.7495, 35.3)),
        (145.125, 12.81, (1.43875, 94.9)),
        (-226.072, 0.15, None),  # 5
        (2011.936, 11.15, (1.43387, 95.1)),
        (-107.601, 11.82, None),
        (249.853, 9.83, (1.43387, 95.1)),
        (-149.851, 2.41, None),
        (-100.905, 2.37, (1.7495, 35.3)),  # 10
        (-146.816, 0.15, None),
        (138.167, 10.38, (1.59522, 67.7)),
        (-198.196, 2.0, None),
        (48.85, 5.25, (1.741, 52.6)),
        (67.517, d15, None),  # 15
        (78.618, 1.0, (1.883, 40.8)),
        (15.191, 5.28, None),
        (-48.678, 6.22, (1.80809, 22.8)),
        (-12.679, 0.75, (1.883, 40.8)),
        (81.208, 0.18, None),  # 20
        (29.871, 3.18, (1.6668, 33)),
        (79.591, d22, None),
        (-29.087, 0.75, (1.757, 47.8)),
        (40.552, 2.71, (1.84649, 23.9)),
        (7232.29, d25, None),  # 25
        (-199.696, 3.21, (1.64, 60.1)),
        (-41.168, 0.15, None),
        (83.319, 3.61, (1.51633, 64.1)),
        (-112.016, d29, None),
        (INF, 0.15, None),  # 30: stop
        (68.727, 7.77, (1.51742, 52.4)),
        (-31.638, 1.0, (1.834, 37.2)),
        (-164.778, 33.2, None),
        (74.176, 5.53, (1.51633, 64.1)),
        (-48.389, 1.68, None),  # 35
        (-143.574, 1.0, (1.7725, 49.6)),
        (22.16, 9.76, (1.50127, 56.5)),
        (-48.141, 0.14, None),
        (79.676, 6.67, (1.48749, 70.2)),
        (-27.732, 1.0, (1.883, 40.8)),  # 40
        (131.646, 0.13, None),
        (37.163, 7.05, (1.48749, 70.2)),
        (-44.941, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),  # 45
        (INF, 6.92, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10168546B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

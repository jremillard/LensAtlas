"""US10338360B2/table-28: zoom lens, 16 elements, 56.037 to 290.976 mm, f/4.1 to 6.45. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d19, d24, d27
    1: (56.037, 4.1, 14.7, 2.338, 23.63, 3.824, 20.83, 14.449, 38.067143),
    2: (99.98, 4.88, 8.1, 38.01, 20.402, 7.053, 12.916, 11.1, 49.331892),
    3: (290.976, 6.45, 2.8, 76.959, 7.614, 19.841, 2.172, 3.408, 67.777464),
}


def rows(d5, d11, d17, d19, d24, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (57.404, 5.94, (1.48749, 70.24)),  # 1
        (297.397, 0.15, None),
        (86.414, 1.7, (1.79952, 42.22)),
        (37.911, 8.27, (1.48749, 70.24)),
        (299.133, d5, None),  # 5
        (-72.87, 1.2, (1.79952, 42.22)),
        (25.156, 3.142, (1.7552, 27.51)),
        (180.148, 2.208, None),
        (-81.394, 4.241, (1.84666, 23.88)),
        (-26.838, 1.1, (1.883, 40.8)),  # 10
        (223.027, d11, None),
        (111.937, 3.859, (1.603, 65.44)),
        (-167.214, 0.2, None),
        (65.846, 4.964, (1.53775, 74.7)),
        (-31.545, 1.2, (1.90366, 31.31)),  # 15
        (-43.474, 2.7, None),
        (INF, d17, None),  # 17: stop
        (-37.62, 1.1, (1.85026, 32.27)),
        (-89.821, d19, None),
        (108.347, 3.54, (1.72, 43.69)),  # 20
        (-50.926, 0.2, None),
        (43.634, 5.272, (1.497, 81.55)),
        (-39.401, 1.0, (1.90366, 31.31)),
        (-222.674, d24, None),
        (-71.992, 2.11, (1.84666, 23.78)),  # 25
        (-32.089, 1.0, (1.72916, 54.68)),
        (35.857, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-28")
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

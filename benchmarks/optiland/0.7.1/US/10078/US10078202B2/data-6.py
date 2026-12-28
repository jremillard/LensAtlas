"""US10078202B2/data-6: zoom lens, 23 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d6, d10, d17, d22
    1: (72.0, 2.9, 16.72, 6.18, 1.58, 29.79, 19.56),
    2: (135.0, 2.9, 9.1, 31.55, 8.86, 15.19, 1.5),
    3: (194.0, 2.9, 6.36, 39.07, 12.05, 1.5, 4.48),
}


def rows(d6, d10, d17, d22):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (245.376, 1.8, (1.66998, 39.3)),  # 1
        (105.515, 1.23, None),
        (125.813, 9.16, (1.497, 81.5)),
        (-298.52, 0.15, None),
        (70.351, 6.91, (1.497, 81.5)),  # 5
        (163.82, d6, None),
        (50.753, 1.8, (1.84666, 23.8)),
        (40.85, 1.03, None),
        (45.701, 7.79, (1.497, 81.5)),
        (14640.067, d10, None),  # 10
        (494.77, 1.2, (1.804, 46.6)),
        (33.19, 6.01, None),
        (-86.852, 5.24, (1.497, 81.5)),
        (36.971, 5.23, (1.84666, 23.8)),
        (511.778, 2.86, None),  # 15
        (-57.664, 1.25, (1.804, 46.6)),
        (1933.632, d17, None),
        (257.322, 4.28, (1.804, 46.6)),
        (-91.996, 0.15, None),
        (412.434, 5.58, (1.497, 81.5)),  # 20
        (-49.191, 1.2, (1.834, 37.2)),
        (-142.777, d22, None),
        (INF, 0.39, None),  # 23: stop
        (56.647, 3.93, (1.7725, 49.6)),
        (143.379, 0.15, None),  # 25
        (45.975, 4.75, (1.7725, 49.6)),
        (63.538, 1.84, None),
        (334.076, 1.5, (1.74, 28.3)),
        (33.966, 5.99, (1.497, 81.5)),
        (-1299.269, 2.0, None),  # 30
        (119.244, 4.97, (1.80518, 25.4)),
        (-56.448, 1.2, (1.59551, 39.2)),
        (34.651, 4.39, None),
        (-65.294, 1.2, (1.744, 44.8)),
        (-443.105, 4.94, None),  # 35
        (552.461, 5.14, (1.83481, 42.7)),
        (-64.237, 0.15, None),
        (234.299, 7.98, (1.53996, 59.5)),
        (-32.344, 1.5, (1.834, 37.2)),
        (-540.946, 15.23, None),  # 40
        (80.918, 4.53, (1.7725, 49.6)),
        (294.18, 54.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10078202B2/data-6")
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

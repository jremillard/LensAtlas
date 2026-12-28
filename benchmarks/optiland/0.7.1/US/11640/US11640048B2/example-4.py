"""US11640048B2/example-4: zoom lens, 14 elements, 56.66 to 242.5 mm, f/4.66 to 7.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d25
    1: (56.66, 4.66, 13.55, 5.29, 20.11, 20.52, 19.93, 19.19),
    2: (120.0, 6.45, 6.49, 31.1, 11.35, 12.46, 12.35, 43.59),
    3: (242.5, 7.1, 3.22, 60.29, 3.78, 9.77, 1.99, 64.21),
}


def rows(d5, d8, d14, d19, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (54.161, 4.01, (1.48749, 70.2)),  # 1
        (517.689, 0.19, None),
        (68.798, 1.59, (1.804, 46.5)),
        (33.441, 5.0, (1.497, 81.5)),
        (187.847, d5, None),  # 5
        (-76.37, 1.27, (1.734, 51.5)),
        (17.449, 2.25, (1.90366, 31.3)),
        (36.974, d8, None),
        (-224.39, 1.28, (1.91082, 35.3)),
        (22.509, 3.27, (1.497, 81.5)),  # 10
        (-57.451, 0.18, None),
        (29.278, 2.44, (1.76182, 26.5)),
        (4256.814, 1.99, None),
        (INF, d14, None),  # 14: stop
        (-57.385, 0.88, (1.8, 29.8)),  # 15
        (31.316, 4.67, (1.51823, 58.9)),
        (-27.281, 0.19, None),
        (42.756, 3.05, (1.7725, 49.6)),
        (-140.236, d19, None),
        (-217.902, 1.29, (1.48749, 70.2)),  # 20
        (35.049, 3.24, None),
        (-12421.334, 2.74, (1.7552, 27.5)),
        (-34.005, 3.87, None),
        (-28.087, 1.3, (1.804, 46.5)),
        (108.247, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-4")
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

"""US8179609B2/embodiment-2: zoom lens, 20 elements, 8 to 135.98 mm, f/1.8 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d10, d17, d20, d24, d39
    1: (8.0, 1.8, 34.51, 0.5, 52.27, 2.12, 1.97, 7.619525),
    2: (16.45, 1.8, 18.49, 19.05, 22.17, 7.71, 7.93, 7.630076),
    3: (135.98, 2.2, 2.32, 46.44, 6.52, 1.72, 2.18, 7.617114),
}


def rows(d10, d17, d20, d24, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (-227.435, 2.2, (1.7847, 26.3)),  # 1
        (138.218, 6.29, None),
        (148.718, 12.89, (1.43387, 95.1)),
        (-103.869, 6.68, None),
        (184.34, 5.02, (1.43387, 95.1)),  # 5
        (-1372.972, 0.45, None),
        (104.339, 6.86, (1.5924, 68.3)),
        (3343.803, 0.15, None),
        (56.116, 6.26, (1.7725, 49.6)),
        (112.801, d10, None),  # 10
        (72.784, 0.9, (1.883, 40.8)),
        (13.639, 5.39, None),
        (-33.777, 6.08, (1.80809, 22.8)),
        (-10.873, 0.7, (1.883, 40.8)),
        (117.634, 0.2, None),  # 15
        (31.031, 2.19, (1.6668, 33)),
        (91.395, d17, None),
        (-32.813, 0.7, (1.757, 47.8)),
        (64.159, 2.38, (1.84649, 23.9)),
        (-683.326, d20, None),  # 20
        (-145.606, 3.26, (1.63854, 55.4)),
        (-35.516, 0.15, None),
        (102.061, 3.39, (1.51633, 64.1)),
        (-91.407, d24, None),
        (INF, 1.8, None),  # 25: stop
        (44.586, 5.88, (1.51742, 52.4)),
        (-42.605, 0.9, (1.83481, 42.7)),
        (-308.506, 32.4, None),
        (-1696.626, 0.8, (1.801, 35)),
        (20.859, 6.74, (1.51823, 58.9)),  # 30
        (-58.596, 0.15, None),
        (101.955, 6.46, (1.497, 81.5)),
        (-19.978, 0.9, (1.883, 40.8)),
        (-64.751, 0.2, None),
        (94.895, 5.07, (1.54814, 45.8)),  # 35
        (-28.534, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-2")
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

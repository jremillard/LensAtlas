"""US8179609B2/embodiment-9: zoom lens, 22 elements, 7.8 to 169.34 mm, f/1.8 to 2.41. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d25, d42
    1: (7.8, 1.8, 35.19, 0.47, 59.96, 7.45, 12.04, 7.008044),
    2: (16.41, 1.79, 18.53, 21.39, 24.28, 14.28, 19.98, 7.01892),
    3: (169.34, 2.41, 1.86, 53.06, 12.05, 1.44, 13.36, 7.042088),
}


def rows(d11, d18, d21, d25, d42):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (-264.864, 2.3, (1.72047, 34.7)),  # 1
        (154.672, 4.15, None),
        (376.534, 2.2, (1.84666, 23.8)),
        (198.226, 9.93, (1.43875, 94.9)),
        (-191.683, 0.4, None),  # 5
        (175.631, 8.85, (1.43387, 95.1)),
        (-274.451, 0.48, None),
        (118.633, 10.4, (1.5924, 68.3)),
        (-358.134, 0.15, None),
        (60.146, 7.15, (1.72916, 54.7)),  # 10
        (115.839, d11, None),
        (66.475, 1.0, (1.883, 40.8)),
        (14.865, 7.25, None),
        (-52.846, 7.26, (1.80809, 22.8)),
        (-13.333, 0.75, (1.883, 40.8)),  # 15
        (88.035, 0.18, None),
        (29.18, 2.35, (1.6668, 33)),
        (61.23, d18, None),
        (-38.685, 0.75, (1.757, 47.8)),
        (78.41, 2.05, (1.84649, 23.9)),  # 20
        (-963.952, d21, None),
        (-145.703, 3.0, (1.64, 60.1)),
        (-43.281, 0.15, None),
        (99.795, 3.46, (1.51633, 64.1)),
        (-99.576, d25, None),  # 25
        (INF, 2.0, None),  # 26: stop
        (65.397, 5.5, (1.51742, 52.4)),
        (-39.725, 1.0, (1.834, 37.2)),
        (-235.59, 36.0, None),
        (-39.576, 2.38, (1.51633, 64.1)),  # 30
        (-34.024, 0.81, None),
        (295.462, 0.8, (1.801, 35)),
        (33.171, 5.33, (1.50127, 56.5)),
        (-92.205, 0.15, None),
        (79.874, 4.91, (1.48749, 70.2)),  # 35
        (-41.371, 0.85, (1.883, 40.8)),
        (-116.183, 0.29, None),
        (60.283, 3.66, (1.51633, 64.1)),
        (-86.753, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),  # 40
        (INF, 13.2, (1.51633, 64.1)),
        (INF, d42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-9")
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

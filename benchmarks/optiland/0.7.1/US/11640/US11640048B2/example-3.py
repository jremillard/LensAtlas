"""US11640048B2/example-3: zoom lens, 11 elements, 103 to 388.48 mm, f/5.18 to 8.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d17, d21
    1: (103.0, 5.18, 11.86, 18.23, 42.44, 32.34, 23.03, 41.1),
    2: (200.0, 6.7, 6.17, 58.18, 28.95, 18.85, 14.52, 76.59),
    3: (388.48, 8.24, 3.19, 88.23, 1.76, 16.69, 6.46, 114.0),
}


def rows(d4, d7, d12, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (91.313, 2.2, (1.8515, 40.8)),  # 1
        (59.4, 0.2, None),
        (58.75, 7.68, (1.497, 81.5)),
        (-311.05, d4, None),
        (-91.242, 1.17, (1.72916, 54.7)),  # 5
        (30.792, 2.91, (1.90366, 31.3)),
        (72.188, d7, None),
        (48.06, 5.56, (1.497, 81.5)),
        (-37.205, 1.93, None),
        (-34.091, 1.17, (1.804, 46.5)),  # 10
        (-76.576, 6.66, None),
        (INF, d12, None),  # 12: stop
        (-483.942, 1.19, (1.90366, 31.3)),
        (39.404, 4.99, (1.51823, 58.9)),
        (-46.069, 0.21, None),  # 15
        (41.211, 3.06, (1.62004, 36.3)),
        (278.576, d17, None),
        (-83.154, 2.04, (1.84666, 23.8)),
        (-47.929, 4.2, None),
        (-47.194, 1.18, (1.59282, 68.6)),  # 20
        (36.699, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-3")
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

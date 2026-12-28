"""US9151935B2/example-2: zoom lens, 24 elements, 205 to 389.98 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d8, d18, d23
    1: (205.0, 4.12, 6.02, 48.66, 24.19, 37.67),
    2: (294.31, 4.12, 4.2, 71.41, 13.37, 25.75),
    3: (389.98, 4.12, 3.18, 83.66, 1.97, 24.9),
}


def rows(d8, d18, d23):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (247.326, 8.8, (1.48749, 70.2)),  # 1
        (-1567.532, 0.3, None),
        (328.296, 3.55, (1.8061, 33.3)),
        (134.269, 0.11, None),
        (135.763, 11.29, (1.43387, 95.1)),  # 5
        (INF, 0.6, None),
        (129.23, 9.92, (1.497, 81.5)),
        (717.102, d8, None),
        (132.013, 6.79, (1.90366, 31.3)),
        (-104.139, 2.3, (1.6968, 55.5)),  # 10
        (75.596, 3.65, None),
        (784.914, 2.1, (1.6968, 55.5)),
        (55.155, 4.94, (1.90366, 31.3)),
        (333.601, 2.2, None),
        (-146.679, 2.0, (1.83481, 42.7)),  # 15
        (82.382, 5.54, None),
        (-70.878, 1.95, (1.83481, 42.7)),
        (-654.155, d18, None),
        (502.523, 4.49, (1.59282, 68.6)),
        (-111.266, 0.15, None),  # 20
        (88.152, 2.2, (1.90366, 31.3)),
        (50.28, 7.88, (1.59282, 68.6)),
        (-534.97, d23, None),
        (-66.739, 2.0, (1.61545, 43)),
        (-363.217, 4.29, (1.59282, 68.6)),  # 25
        (-113.41, 2.09, None),
        (78.698, 7.24, (1.59282, 68.6)),
        (-153.527, 10.65, None),
        (INF, 19.38, None),  # 29: stop
        (313.357, 2.73, (1.8061, 33.3)),  # 30
        (-110.907, 1.55, (1.51633, 64.1)),
        (73.513, 2.83, None),
        (-126.007, 1.5, (1.6516, 58.5)),
        (76.373, 4.13, None),
        (127.851, 3.34, (1.58913, 61.1)),  # 35
        (-121.15, 0.15, None),
        (82.507, 4.21, (1.62299, 58.2)),
        (-113.83, 1.15, None),
        (-61.636, 1.6, (1.8061, 33.3)),
        (241.972, 55.75, None),  # 40
        (82.944, 6.82, (1.58144, 40.8)),
        (-106.718, 2.0, (1.883, 40.8)),
        (-397.505, 67.3, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9151935B2/example-2")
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

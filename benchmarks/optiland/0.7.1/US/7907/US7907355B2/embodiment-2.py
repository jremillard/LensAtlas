"""US7907355B2/embodiment-2: zoom lens, 25 elements, 8 to 120 mm, f/2.5 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d22, d32, d35, d52
    1: (8.0, 2.5, 34.51, 0.72, 40.93, 8.6, 6.973549),
    2: (30.98, 2.5, 10.07, 29.25, 8.71, 12.29, 6.972508),
    3: (120.0, 4.6, 2.62, 41.8, 7.2, 1.25, 6.95558),
}


def rows(d22, d32, d35, d52):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (626.617, 2.1, (1.6968, 55.5)),  # 1
        (43.369, 18.11, None),
        (-164.881, 1.85, (1.7725, 49.6)),
        (99.926, 0.13, None),
        (67.819, 5.32, (1.92286, 18.9)),  # 5
        (173.326, 5.04, None),
        (331.002, 9.87, (1.50137, 56.4)),
        (-55.526, 5.0, None),
        (-61.482, 7.15, (1.497, 81.5)),
        (-33.919, 1.6, (1.71736, 29.5)),  # 10
        (-55.046, 3.5, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 5.8, (1.4165, 52.2)),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 3.5, None),  # 15
        (158.721, 1.5, (1.68893, 31.1)),
        (44.817, 9.45, (1.43875, 95)),
        (-241.117, 0.15, None),
        (76.382, 5.47, (1.497, 81.5)),
        (2673.266, 0.15, None),  # 20
        (53.747, 6.9, (1.60311, 60.6)),
        (-1332.876, d22, None),
        (42.431, 1.0, (1.83481, 42.7)),
        (14.175, 2.99, None),
        (-78.462, 0.75, (1.83481, 42.7)),  # 25
        (25.46, 0.72, None),
        (19.32, 4.0, (1.80518, 25.4)),
        (-32.165, 0.53, None),
        (-21.274, 0.75, (1.83481, 42.7)),
        (30.511, 0.95, None),  # 30
        (29.362, 1.57, (1.64769, 33.8)),
        (112.539, d32, None),
        (-26.486, 0.75, (1.7432, 49.3)),
        (31.988, 3.28, (1.80515, 25.5)),
        (4236.863, d35, None),  # 35
        (INF, 1.5, None),  # 36: stop
        (101.596, 5.79, (1.51633, 64.1)),
        (-34.478, 0.2, None),
        (238.12, 4.45, (1.50127, 56.5)),
        (-52.15, 0.2, None),  # 40
        (50.308, 7.92, (1.50127, 56.5)),
        (-30.017, 1.0, (2.0033, 28.3)),
        (-189.622, 36.95, None),
        (70.854, 0.8, (1.83481, 42.7)),
        (24.071, 6.99, (1.54814, 45.8)),  # 45
        (-27.976, 2.35, None),
        (2059.912, 3.49, (1.48749, 70.2)),
        (-21.315, 0.8, (1.883, 40.8)),
        (-89.095, 5.28, None),
        (INF, 33.0, (1.60859, 46.4)),  # 50
        (INF, 13.2, (1.51633, 64.2)),
        (INF, d52, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7907355B2/embodiment-2")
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

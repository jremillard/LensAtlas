"""US12422653B2/example-1: zoom lens, 16 elements, 28.8 to 79.99 mm, f/5.6 to 5.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (28.8, 5.6, 16.9, 1.0, 19.68),
    2: (41.71, 5.6, 11.85, 19.07, 14.97),
    3: (79.99, 5.59, 6.24, 38.36, 1.0),
}


def rows(d6, d15):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (61.533, 1.0, (1.85478, 24.8)),  # 1
        (41.3, 0.3, None),
        (43.262, 2.96, (1.6968, 55.5)),
        (91.486, 0.1, None),
        (66.448, 3.23, (1.59522, 67.7)),  # 5
        (-18590.409, d6, None),
        (17.356, 1.0, (1.804, 46.5)),
        (14.61, 2.32, None),
        (708.342, 1.0, (1.804, 46.5)),
        (13.667, 1.96, (1.8081, 22.8)),  # 10
        (33.241, 3.45, None),
        (-20.964, 0.84, (1.883, 40.8)),
        (-32.689, 0.0, None),
        (67.508, 1.13, (1.90525, 35)),
        (108.263, d15, None),  # 15
        (INF, 1.32, None),  # 16: stop
        (INF, 10.0, (1.51633, 64.1)),
        (INF, 10.0, (1.51633, 64.1)),
        (INF, 1.0, None),
        (INF, 10.0, (1.51633, 64.1)),  # 20
        (INF, 10.0, (1.51633, 64.1)),
        (INF, 1.0, None),
        (32.482, 2.44, (1.53775, 74.7)),
        (-33.96, 0.1, None),
        (16.125, 3.15, (1.43875, 94.9)),  # 25
        (-40.802, 1.03, (1.85478, 24.8)),
        (97.774, 5.37, None),
        (26.279, 2.95, (1.72047, 34.7)),
        (-14.43, 0.82, (1.6968, 55.5)),
        (11.44, 2.59, None),  # 30
        (-14.957, 0.78, (1.883, 40.8)),
        (-19.637, 1.4, None),
        (53.143, 0.78, (1.9165, 31.6)),
        (17.979, 2.05, (1.68893, 31.1)),
        (-79.431, 33.27, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12422653B2/example-1")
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

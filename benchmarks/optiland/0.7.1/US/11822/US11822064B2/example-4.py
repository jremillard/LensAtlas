"""US11822064B2/example-4: zoom lens, 16 elements, 73 to 195 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d5, d10, d16, d22, d25, d27, d29
    1: (73.0, 2.88, 16.51, 1.0, 3.0, 34.13, 6.98, 11.62, 12.23, 17.6, 13.87),
    2: (130.0, 2.88, 9.45, 13.35, 24.57, 17.53, 2.0, 8.23, 15.61, 10.95, 20.52),
    3: (195.0, 2.88, 6.33, 21.0, 37.92, 4.18, 2.0, 2.0, 21.84, 2.52, 28.95),
}


def rows(d3, d5, d10, d16, d22, d25, d27, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (92.312, 2.9, (1.85478, 24.8)),  # 1
        (70.088, 10.66, (1.43875, 94.7)),
        (-2073.607, d3, None),
        (69.082, 7.62, (1.497, 81.5)),
        (500.594, d5, None),  # 5
        (-27099.337, 1.5, (1.6393, 44.9)),
        (55.029, 3.81, None),
        (-103.351, 1.5, (1.71999, 50.2)),
        (42.906, 3.81, (1.89286, 20.4)),
        (129.14, d10, None),  # 10
        (77.231, 5.02, (1.8515, 40.8)),
        (-89.699, 1.28, None),
        (-51.648, 1.5, (1.74077, 27.8)),
        (57.745, 0.2, None),
        (54.109, 3.45, (2.001, 29.1)),  # 15
        (234.314, d16, None),
        (INF, 2.08, None),  # 17: stop
        (-1442.673, 3.8, (1.90043, 37.4)),
        (-56.569, 0.2, None),
        (44.027, 7.02, (1.59522, 67.7)),  # 20
        (-43.323, 1.7, (2.00069, 25.5)),
        (300.867, d22, None),
        (387.579, 3.63, (1.85896, 22.7)),
        (-38.061, 1.3, (1.8515, 40.8)),
        (30.465, d25, None),  # 25
        (58.401, 8.23, (1.56883, 56.4)),
        (-40.643, d27, None),
        (-50.173, 1.8, (1.883, 40.8)),
        (-500.0, d29, None),
        (INF, 0.2, (1.51633, 64.1)),  # 30
        (INF, 4.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11822064B2/example-4")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

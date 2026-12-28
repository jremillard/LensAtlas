"""US12422653B2/example-4: zoom lens, 17 elements, 28.8 to 80 mm, f/3.97 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20, d25, d30, d33
    1: (28.8, 3.97, 16.9, 0.2, 18.94, 2.12, 7.59, 1.09, 1.47, 26.18),
    2: (41.37, 3.94, 11.94, 6.54, 12.7, 2.02, 7.34, 2.14, 1.39, 25.45),
    3: (80.0, 4.0, 6.24, 14.11, 1.27, 5.87, 6.24, 1.28, 1.39, 27.41),
}


def rows(d7, d14, d17, d20, d25, d30, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.1, None),  # 1
        (50.402, 1.92, (1.8081, 22.8)),
        (35.017, 4.14, None),
        (61.018, 3.6, (1.59522, 67.7)),
        (-198.013, 0.1, None),  # 5
        (27.196, 5.68, (1.43875, 94.7)),
        (-272.077, d7, None),
        (-355.44, 1.0, (1.85026, 32.3)),
        (15.895, 3.19, None),
        (-22.643, 1.0, (1.51633, 64.1)),  # 10
        (20.214, 2.59, (1.8081, 22.8)),
        (-80.071, 0.76, None),
        (-29.267, 0.84, (1.72916, 54.7)),
        (-57.323, d14, None),
        (60.994, 3.23, (1.734, 51.5)),  # 15
        (-15.526, 0.97, (1.8919, 37.1)),
        (-41.517, d17, None),
        (INF, 11.32, None),  # 18: stop
        (INF, 15.0, None),
        (INF, d20, None),  # 20
        (27.859, 2.49, (1.53775, 74.7)),
        (-38.892, 0.1, None),
        (25.863, 2.81, (1.43875, 94.7)),
        (-27.911, 1.03, (1.85478, 24.8)),
        (771.99, d25, None),  # 25
        (38.655, 2.8, (1.74, 28.3)),
        (-19.882, 0.82, (1.70154, 41.2)),
        (13.777, 3.68, None),
        (-20.635, 0.78, (1.6968, 55.5)),
        (-69.361, d30, None),  # 30
        (40.925, 0.78, (1.9165, 31.6)),
        (38.915, 1.54, (1.7936, 37.1)),
        (-134.889, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12422653B2/example-4")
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

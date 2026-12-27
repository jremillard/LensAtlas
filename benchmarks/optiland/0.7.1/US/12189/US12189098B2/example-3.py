"""US12189098B2/example-3: zoom lens, 10 elements, 70 to 150 mm, f/4.12 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d17, d19
    1: (70.0, 4.12, 8.81, 5.12, 27.7, 2.91, 10.66, 40.43),
    2: (105.54, 4.84, None, 18.76, 14.07, 3.43, 13.75, 36.82),
    3: (150.0, 4.84, None, 29.91, 2.91, 3.86, 27.2, 22.94),
}


def rows(d6, d9, d15, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (133.782, 4.13, (1.497, 81.6)),  # 1
        (-133.782, 0.2, None),
        (35.717, 5.68, (1.497, 81.6)),
        (201.019, 9.86, None),
        (11281.738, 1.2, (1.7495, 35.3)),  # 5
        (56.45, d6, None),
        (-74.976, 0.7, (1.95375, 32.3)),
        (18.809, 1.6, (1.94594, 18)),
        (51.428, d9, None),
        (INF, 0.65, None),  # 10: stop
        (18.732, 4.48, (1.63854, 55.4)),
        (-41.72, 0.2, None),
        (40.386, 5.67, (1.59282, 68.6)),
        (-16.362, 0.8, (2.0033, 28.3)),
        (-1420.006, d15, None),  # 15
        (-31.427, 0.7, (1.53775, 74.7)),
        (15.859, d17, None),
        (45.758, 3.47, (1.7495, 35.3)),
        (-104.537, d19, None),
        (INF, 1.2, (1.51633, 64.1)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12189098B2/example-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
